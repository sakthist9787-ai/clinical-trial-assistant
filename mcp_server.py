from mcp.server.mcpserver import MCPServer
from assistant import answer

server = MCPServer("clinical-trial-protocols")

def as_result(question):
    # Return the exact protocol text with its status and source
    status, result, score = answer(question)
    if not result:
        return {"status": status}
    output = {
        "status": status,
        "answer": result["text"],
        "source": f"{result['source']} - {result['heading']}",
    }
    if "rule" in result:
        output["rule"] = result["rule"]
    return output

@server.tool()
def search_protocol(question: str) -> dict:
    """Find a rule in a study protocol: who can join, who cannot join,
    planned visit days, or how to report deviations.
    Pass the full question, including the study code, such as ABC-101."""
    return as_result(question)

@server.tool()
def check_visit_window(study: str, visit: int, day: int) -> dict:
    """Check if a visit happened on an allowed day.
    Needs the study code, the visit number and the actual day."""
    return as_result(f"{study} Visit {visit} on Day {day}")

if __name__ == "__main__":
    server.run()