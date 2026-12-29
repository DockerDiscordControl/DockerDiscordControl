# -*- coding: utf-8 -*-
"""A running game server that never answered its player query stays 🟢.

THE FINDING (operator, 2026-12-28): V Rising ran fine, but its Discord line
showed ⚠️ "Game not answering" for days. The server simply does not answer
Steam queries - its ServerHostSettings.json has "ListOnSteam": false - so the
support probe found it silent and the status loop marked it. The operator:
a started container with a ⚠️ only because the server is not listed is not
a warning worth showing.

THE CONTRACT: the ⚠️ means "this game server answered once and has stopped"
- the hung-game case (the Enshrouded server of 2026-09-28 that died behind a
running container had answered for months). A server the probe never heard
from is a setting, not a fault: it is drawn 🟢 without a player count, like
a token server without its token. Neither kind is queried in the status loop.

HOW THIS TEST CAN FAIL: a never-answering server is marked silent, a server
that fell silent is not, or either is queried every cycle again.

COUNTER-CHECK (2026-12-29): with the status loop setting game_silent from
the verdict alone (before this change), the first case went red; with
fell_silent() ignoring the 'demoted' flag, the verdict-store cases did.
"""

from services.infrastructure.game_query_support_service import GameQuerySupportService
from tests.unit.cogs.test_status_enrichment_skip import _cfg, _enrich, _query_service, _running, _support


async def test_the_status_loop_leaves_a_never_answering_server_green():
    results = {"vrising": _running("vrising"), "enshrouded": _running("enshrouded")}
    svc = _query_service()
    await _enrich(results, _cfg("vrising", "enshrouded"), svc,
                  _support({"vrising": False, "enshrouded": False}, fell_silent={"enshrouded"}))
    assert results["vrising"].game_silent is False, "never answered: a setting, not a fault"
    assert results["enshrouded"].game_silent is True, "answered once, now silent: ⚠️"
    svc.get_bulk_game_queries.assert_not_called()


def test_the_verdict_store_knows_which_kind_it_is(tmp_path):
    store = GameQuerySupportService(path=tmp_path / "query_support.json")
    # Never answered through its whole window: final negative, not demoted.
    store.record_result("vrising", False, now_wall=1000.0)
    store.record_result("vrising", False, now_wall=1000.0 + 16 * 60)
    assert store.is_final("vrising") and store.is_supported("vrising") is False
    assert store.fell_silent("vrising") is False

    # Answered, then failed its live queries: demoted, then final negative.
    store.record_result("enshrouded", True, protocol="source")
    for _ in range(10):
        if store.note_query_failure("enshrouded"):
            break
    assert store.fell_silent("enshrouded") is True
    assert store.fell_silent("unknown") is False
    store.record_result("enshrouded", True, protocol="source")
    assert store.fell_silent("enshrouded") is False, "answering again clears it"
