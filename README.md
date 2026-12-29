# Clinical Trial Document Assistant

A LangGraph agent that answers questions about study protocols and shows the exact text with its source.
It runs locally with llama3.2 through Ollama. All documents are fictional, for testing only.

## How it works
1. llama3.2 reads the question and picks a tool: protocol search or visit window checker.
2. The tool returns exact protocol text or a calculated date window, with the source.
3. If a tool call fails, a fallback step answers the original question directly.
4. If no tool fits, the agent says it can only answer questions about the protocols.

## Run
1. Install Ollama, then run `ollama pull llama3.2`
2. `pip install -r requirements.txt`
3. `python agent.py`

## MCP server
`mcp_server.py` offers the same two tools to any MCP app. Here it is working in Claude Desktop:

![Claude Desktop answering a visit window question](demo.png)

In Claude Desktop, Claude writes the reply using these tools, so check it against the source shown.
`python test_mcp.py` tests the server: 4 of 4 tool calls correct.


## Tests
- `python test_agent.py` - agent: 8 of 8 passed (one question accepts either tool)
- `python test_assistant.py` - search: all 7 answerable questions got the right section or calculation, and none of the 3 without an answer was marked FOUND
- `python search_meaning.py` - reworded questions: keyword search found 0 of 5, meaning search found 5 of 5
- `python check_window.py` - visit windows: 6 of 6 correct

## Design choices
- The model only chooses the tool. It never writes the answer, so it cannot invent a rule.
- Visit dates are calculated with plain Python, not by an AI model.
- Answers are marked FOUND, PLEASE CHECK or NOT FOUND. A question with no answer scored 0.32 while a correct match scored 0.29, so one cutoff was not enough.
- In testing, the model sent bad values in different forms (`None`, `[]`), so I added one fallback step for any failed tool call.

## Limits
Three short fictional protocols and a small test set. The cutoffs and prompts need testing on more questions.