"""Offline tests with a fake model (no API key needed)."""
from types import SimpleNamespace as NS
import pytest
from task1.agent import process, history
from task5.tools import execute, run

def fake(content=None, calls=None):
    return lambda *a, **k: NS(content=content, tool_calls=calls)

def test_ticket_saved(tmp_path):
    db = str(tmp_path / "t.db")
    process("motor smoking", fake('{"category":"Electrical","priority":"High","reason":"smoke"}'), db)
    assert history(db)[0]["priority"] == "High"

def test_bad_category_rejected(tmp_path):
    with pytest.raises(ValueError):
        process("x", fake('{"category":"Magic","priority":"High","reason":"-"}'), str(tmp_path / "t.db"))

def test_tool_call():
    call = NS(function=NS(name="calculate_downtime", arguments='{"hours":8,"cost_per_hour":1500}'))
    assert run("q", fake(calls=[call]))["tool_results"][0]["result"] == {"downtime_cost": 12000}

@pytest.mark.parametrize("args", ['{"hours":"8","cost_per_hour":1}', '{"hours":-1,"cost_per_hour":1}',
                                  '{"hours":1}', '{"hours":1,"cost_per_hour":1,"x":1}', 'junk'])
def test_strict_validation(args):
    assert execute("calculate_downtime", args)["status"] == "error"
