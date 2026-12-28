# OpsFlo AI Developer Assessment: Task 1 + Task 5

## Setup (Python 3.10+)
    pip install -r requirements.txt
    export GEMINI_API_KEY=your_key     # Windows PowerShell: $env:GEMINI_API_KEY="your_key"
    streamlit run app.py
    python run_samples.py            # writes samples/outputs.json
    python -m pytest                 # offline tests

## How it works
- **Task 1** (`task1/agent.py`): complaint -> LLM (JSON mode) -> Pydantic validation (one retry) -> SQLite.
- **Task 5** (`task5/tools.py`): request -> LLM picks a tool -> strict schema validation -> Python runs it -> structured output. Decision, arguments and result are logged to `tool_calls.log`.
