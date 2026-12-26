# -*- coding: utf-8 -*-
"""A container in a crash loop gets no final query verdict while it loops.

THE FINDING (2026-12-26, operator's Unraid host): the ich777 Wine images
(Icarus, Icarus2, V-Rising) went into a restart loop - the game ran, the
image's watchdog lost it and the container exited, restarted by its policy
every ~15 s. Each down phase lasted seconds, so the status loop practically
always saw the containers RUNNING and note_offline was never called. The
15-min probe window ran on through the loop, and the servers got a FINAL
verdict mid-loop: Icarus and Icarus2 "silent" (re-asked only every 30 min,
so the panel kept its warning half an hour after the fix), V-Rising
"unsupported" - for a server that had never answered, that is permanent.

THE CONTRACT: a changed Docker RestartCount between two status passes counts
as "was offline": the window starts over, as it does for a container seen
stopped. A server that keeps crashing stays in probing; one that runs
steadily but never answers still becomes final after its window.

HOW THIS TEST CAN FAIL: the restart is not passed on to note_offline again
(or the counts are compared on a pass that is skipped), and the looping
container ends final.

COUNTER-CHECK (2026-12-26): the first test was red before the change - final
after 16 one-minute passes with a rising RestartCount.
"""

import time
from unittest.mock import AsyncMock, patch

from cogs.status_handlers import StatusHandlersMixin, restarted_since
from services.docker_status.models import ContainerStatusResult
from services.infrastructure.game_query_support_service import GameQuerySupportService

T0 = 1_000_000.0


def _running(name, restart_count):
    return ContainerStatusResult.success_result(
        docker_name=name, display_name=name, is_running=True, cpu="N/A", ram="N/A",
        uptime="< 1m", details_allowed=True, restart_count=restart_count)


async def _passes(tmp_path, monkeypatch, restart_counts):
    """Run one status pass per minute; the game never answers its query."""
    clock = [T0]
    monkeypatch.setattr(time, "time", lambda: clock[0])
    monkeypatch.setattr(time, "monotonic", lambda: clock[0])
    support = GameQuerySupportService(path=tmp_path / "query_support.json")
    query = AsyncMock()
    query.detect_support = AsyncMock(return_value=(False, None, None))
    mixin = StatusHandlersMixin()
    with patch("services.infrastructure.game_query_support_service.get_game_query_support_service",
               return_value=support), \
         patch("services.infrastructure.game_query_service.get_game_query_service",
               return_value=query), \
         patch("app.utils.web_helpers._get_advanced_setting", return_value=True):
        for count in restart_counts:
            mixin._schedule_support_probes({"game": _running("game", count)}, {})
            await mixin._support_probe_task
            clock[0] += 60.0
    return support._state.get("game") or {}


async def test_a_crash_looping_server_stays_in_probing(tmp_path, monkeypatch):
    # 20 minutes, a restart between every pass: well past the 15-min window.
    entry = await _passes(tmp_path, monkeypatch, list(range(1, 21)))
    assert not entry.get("final"), entry


async def test_a_steady_silent_server_still_becomes_final(tmp_path, monkeypatch):
    # The window still closes for a container that runs on without restarting.
    entry = await _passes(tmp_path, monkeypatch, [5] * 20)
    assert entry.get("final") is True and entry.get("supported") is False, entry


async def test_a_manual_restart_resetting_the_count_also_counts(tmp_path, monkeypatch):
    # A manual start sets RestartCount back to 0: a change, not only a rise.
    entry = await _passes(tmp_path, monkeypatch, [7] * 14 + [0] + [0] * 5)
    assert not entry.get("final"), entry


def test_the_first_sighting_is_not_a_restart():
    seen = {}
    assert restarted_since(seen, {"game": _running("game", 9)}) == []
    assert restarted_since(seen, {"game": _running("game", 9)}) == []
    assert restarted_since(seen, {"game": _running("game", 10)}) == ["game"]
    # No count (a failed measurement) neither reports nor forgets the last one.
    assert restarted_since(seen, {"game": _running("game", None)}) == []
    assert restarted_since(seen, {"game": _running("game", 11)}) == ["game"]
