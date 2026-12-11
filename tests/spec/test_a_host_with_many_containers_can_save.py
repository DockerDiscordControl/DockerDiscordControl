# -*- coding: utf-8 -*-
"""A host with many containers can save the Containers page.

THE FINDING (GitHub issue #18, 2026-12-11): saving the Containers page
answered "Error: HTTP error 413", with nothing in the log. The panel sends
every named field of the form (app/static/js/panel.js): twenty per
container row of _server_selection.html (display name, four actions, the
query and info fields), one selected_servers per active container, plus the
general settings. Flask 3.1 caps a form at MAX_FORM_PARTS = 1000 and
answers 413 before the view runs - with CSRF on, already in the CSRF check,
which is why the log stayed empty. Fifty containers on a host are enough.
Probed on the live server the same day: 1001 fields 413, 10 fields 400.

THE CONTRACT: a save with the fields of 300 containers reaches the view.

HOW THIS TEST CAN FAIL: the app runs with Flask's default form-part cap
again, or one below what a large host sends.

COUNTER-CHECK (2026-12-11): red before the change (413).
"""

from unittest.mock import MagicMock

import pytest
from werkzeug.datastructures import MultiDict

from tests.spec.panel_client import basic_auth, panel  # noqa: F401 - fixture

ROW_FIELDS = ("display_name", "allow_status", "allow_start", "allow_stop", "allow_restart",
              "query_enabled", "query_protocol", "query_host", "query_port", "query_token",
              "query_joins", "info_version", "info_enabled", "info_show_ip", "info_custom_ip",
              "info_custom_port", "info_custom_text", "info_protected_enabled",
              "info_protected_content", "info_protected_password")


def _containers_form(count):
    names = [f"container-{i}" for i in range(count)]
    form = [(f"{field}_{name}", "0") for name in names for field in ROW_FIELDS]
    form += [("selected_servers", name) for name in names]
    form += [("server_order", "__,__".join(names)), ("language", "en"),
             ("config_split_enabled", "1")]
    return MultiDict(form)


@pytest.fixture
def saved(monkeypatch):
    service = MagicMock()
    service.save_configuration.return_value = MagicMock(
        success=True, message="saved", config_files=[], critical_settings_changed=False,
        timezone_question=None)
    monkeypatch.setattr("services.web.configuration_save_service.get_configuration_save_service",
                        lambda: service)
    return service


def test_three_hundred_containers_reach_the_save(panel, saved):  # noqa: F811
    form = _containers_form(300)
    assert len(list(form.items(multi=True))) > 1000, "the form must be larger than Flask's default cap"

    answer = panel.test_client().post(
        "/save_config_api", data=form, content_type="multipart/form-data",
        headers={**basic_auth(), "X-Requested-With": "XMLHttpRequest"})

    assert answer.status_code != 413, "the save is refused before it reaches the view"
    request = saved.save_configuration.call_args.args[0]
    assert len(request.form_data["selected_servers"]) == 300
