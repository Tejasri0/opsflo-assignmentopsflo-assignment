"""Task 5: tool schemas, strict validation, execution and logging."""
import json, logging
from pydantic import BaseModel, ConfigDict, Field
import llm

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s",
                    handlers=[logging.StreamHandler(), logging.FileHandler("tool_calls.log")])

class Strict(BaseModel):  # no type coercion, no extra fields, no inf/nan
    model_config = ConfigDict(strict=True, extra="forbid", allow_inf_nan=False)

class Downtime(Strict):
    hours: float = Field(ge=0)
    cost_per_hour: float = Field(ge=0)

class Repair(Strict):
    parts_cost: float = Field(ge=0)
    labor_cost: float = Field(ge=0)

class Report(Strict):
    report_text: str = Field(min_length=1)

def calculate_downtime(a):
    return {"downtime_cost": a.hours * a.cost_per_hour}

def estimate_repair_cost(a):
    return {"repair_cost": a.parts_cost + a.labor_cost}

def generate_summary(a):
    message = llm.chat([{"role": "system", "content": "Summarise this maintenance report in 2 sentences."},
                        {"role": "user", "content": a.report_text}])
    return {"summary": message.content}

TOOLS = {"calculate_downtime": (Downtime, calculate_downtime, "Cost of equipment downtime"),
         "estimate_repair_cost": (Repair, estimate_repair_cost, "Total of parts and labour cost"),
         "generate_summary": (Report, generate_summary, "Summarise a maintenance report")}

SPECS = [{"type": "function", "function": {"name": name, "description": doc,
          "parameters": schema.model_json_schema()}} for name, (schema, _, doc) in TOOLS.items()]

def execute(name, raw_args):
    if name not in TOOLS:
        return {"tool": name, "status": "error", "error": "Unknown tool"}
    schema, function, _ = TOOLS[name]
    try:
        args = schema.model_validate_json(raw_args)
        return {"tool": name, "status": "success", "arguments": args.model_dump(), "result": function(args)}
    except Exception as error:
        return {"tool": name, "status": "error", "error": str(error)}

def run(request, chat=llm.chat):
    message = chat([{"role": "system", "content": "Use a tool when it fits. Never invent missing values; ask for them."},
                    {"role": "user", "content": request}], tools=SPECS, tool_choice="auto")
    calls = message.tool_calls or []
    logging.info("decision: %s", [c.function.name for c in calls] or "no tool")
    results = []
    for call in calls:
        logging.info("arguments: %s", call.function.arguments)
        results.append(execute(call.function.name, call.function.arguments))
    output = {"request": request, "tool_results": results, "answer": None if calls else message.content}
    logging.info("final: %s", json.dumps(output))
    return output
