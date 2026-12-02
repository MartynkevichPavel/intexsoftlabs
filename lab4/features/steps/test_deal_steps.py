import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from main import transit

scenarios("../deal.feature")


@pytest.fixture
def ctx():
    return {"status": None, "error": None}


@given(parsers.parse('сделка в статусе "{status}"'))
def given_status(ctx, status):
    ctx["status"] = status


@when(parsers.parse('я перевожу сделку в "{status}"'))
def when_transit(ctx, status):
    ctx["status"] = transit(ctx["status"], status)


@when(parsers.parse('я пытаюсь перевести сделку в "{status}"'))
def when_try_transit(ctx, status):
    try:
        transit(ctx["status"], status)
        ctx["error"] = None
    except ValueError as e:
        ctx["error"] = e


@then(parsers.parse('текущий статус сделки "{status}"'))
def then_status(ctx, status):
    assert ctx["status"] == status


@then("возникает ошибка перехода")
def then_error(ctx):
    assert isinstance(ctx["error"], ValueError)