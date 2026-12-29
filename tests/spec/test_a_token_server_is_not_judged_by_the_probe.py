# -*- coding: utf-8 -*-
"""A game server asked with a token is not judged by the support probe.

THE FINDING (operator's Discord, 2026-12-26): a healthy Satisfactory server
showed ⚠️ "Game not answering" - its HTTPS API said "healthy" the same
minute. The support probe (GameQueryService.detect_support) tries only the
protocols that need no credential, Steam A2S and Minecraft; Satisfactory
and Palworld answer neither, so the probe finds every one of them silent,
whatever its state - the operator's verdict was "final, unsupported" since
July. Four places read that verdict as "the game does not answer": the
status loop skipped the query and set the ⚠️, the info display said "does
not answer", the request builder asked nothing, and the player gate called
the set-up broken. With a token entered the count would never have come.

THE CONTRACT: for a token protocol the probe's verdict is not read. With a
token the server is asked; without one nothing is asked and nothing is
called silent - "we cannot ask" is not "it does not answer". A Steam server
the probe found silent stays skipped and ⚠️ (finding P1).

HOW THIS TEST CAN FAIL: a token server is skipped or called silent on the
probe's word, or a silent Steam server is asked again.

COUNTER-CHECK (2026-12-26): red before the change in all four places.
"""

import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

from cogs import info_extras
from cogs.status_handlers import StatusHandlersMixin
from services.docker_status.models import ContainerStatusResult
from services.infrastructure.game_query_service import GameQueryResult
from services.scheduling import player_gate

SUPPORT_SERVICE = 'services.infrastructure.game_query_support_service.get_game_query_support_service'
SATISFACTORY = {"docker_name": "Satisfactory", "query_enabled": True,
                "query_protocol": "satisfactory", "query_host": "", "query_port": 0,
                "query_token": "APITOKEN"}
STEAM = {"docker_name": "V-Rising", "query_enabled": True, "query_protocol": "source",
         "query_host": "", "query_port": 0}


def _probe_found_silent():
    """The verdict the probe leaves for every server it cannot ask."""
    return SimpleNamespace(is_supported=lambda name: False, get_protocol=lambda name: None,
                           fell_silent=lambda name: True,
                           note_query_success=lambda name: None,
                           note_query_failure=lambda name: None)


def _query_service():
    svc = MagicMock()
    svc.resolve_query_candidates = AsyncMock(return_value=("1.2.3.4", [7777]))
    svc.get_bulk_game_queries = AsyncMock(side_effect=lambda targets: {
        t.container_name: GameQueryResult(success=True, container_name=t.container_name,
                                          players_online=2, max_players=4) for t in targets})
    return svc


def _status_loop(*configs):
    results = {c["docker_name"]: ContainerStatusResult.success_result(
        c["docker_name"], c["docker_name"], True, "1%", "1MB", "1m", True) for c in configs}
    svc = _query_service()
    with patch('app.utils.web_helpers._get_advanced_setting', return_value=True), \
         patch('services.infrastructure.game_query_service.get_game_query_service', return_value=svc), \
         patch(SUPPORT_SERVICE, return_value=_probe_found_silent()), \
         patch('cogs.player_joins.schedule_join_check', lambda *a: None):
        asyncio.run(StatusHandlersMixin()._enrich_status_with_player_counts(
            results, {c["docker_name"]: c for c in configs}))
    asked = [t.container_name for call in svc.get_bulk_game_queries.call_args_list
             for t in call.args[0]]
    return results, asked


def test_the_status_loop_asks_a_token_server_the_probe_found_silent():
    results, asked = _status_loop(SATISFACTORY, STEAM)
    assert asked == ["Satisfactory"], f"asked: {asked}"
    assert results["Satisfactory"].game_silent is False
    assert results["Satisfactory"].players_online == 2
    assert results["V-Rising"].game_silent is True, "a Steam server that fell silent must keep its ⚠️"


def test_without_its_token_it_is_neither_asked_nor_called_silent():
    results, asked = _status_loop({**SATISFACTORY, "query_token": ""})
    assert asked == []
    assert results["Satisfactory"].game_silent is False


def test_the_info_display_does_not_call_it_silent(monkeypatch):
    monkeypatch.setattr(info_extras, "_is_running", lambda name: True)
    asked = []

    async def _request(cfg):
        asked.append(cfg["docker_name"])
        return None
    monkeypatch.setattr(info_extras, "_request_for", _request)
    with patch(SUPPORT_SERVICE, return_value=_probe_found_silent()):
        asyncio.run(info_extras.player_list(SATISFACTORY))
    assert asked == ["Satisfactory"], "the display took the probe's word and asked nothing"


def test_the_request_builder_asks_it_with_its_token():
    with patch('app.utils.web_helpers._get_advanced_setting', return_value=True), \
         patch(SUPPORT_SERVICE, return_value=_probe_found_silent()), \
         patch('services.infrastructure.game_query_service.get_game_query_service',
               return_value=_query_service()):
        request = asyncio.run(info_extras._request_for(SATISFACTORY))
        without = asyncio.run(info_extras._request_for({**SATISFACTORY, "query_token": ""}))
    assert request is not None and request.protocol == "satisfactory"
    assert request.token == "APITOKEN"
    assert without is None


def test_the_player_gate_does_not_call_its_set_up_broken(monkeypatch):
    server = {"Satisfactory": SATISFACTORY}
    monkeypatch.setattr("app.utils.web_helpers._get_advanced_setting", lambda *a: True)
    monkeypatch.setattr("services.config.server_config_service.get_server_config_service",
                        lambda: SimpleNamespace(get_server_by_docker_name=server.get))
    with patch(SUPPORT_SERVICE, return_value=_probe_found_silent()):
        assert player_gate.setup_problem("Satisfactory") is None
        server["Satisfactory"] = {**SATISFACTORY, "query_token": ""}
        assert "token" in (player_gate.setup_problem("Satisfactory") or "")
