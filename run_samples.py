"""Run sample inputs against the real model and save the real outputs."""
import json
from task1.agent import process
from task5.tools import run

inputs = json.load(open("samples/inputs.json"))
outputs = {"task1": [process(x) for x in inputs["task1"]], "task5": [run(x) for x in inputs["task5"]]}
json.dump(outputs, open("samples/outputs.json", "w"), indent=2)
print(json.dumps(outputs, indent=2))
