from mcp.server.fastmcp import FastMCP

mcp = FastMCP("NexusAI Business Tools", host="0.0.0.0", port=8100)


@mcp.tool()
def list_sample_customers() -> list[dict]:
    """Return fictional sample customers for integration testing."""
    return [
        {"id": "cust_demo_1", "name": "Avery Chen", "segment": "Business"},
        {"id": "cust_demo_2", "name": "Jordan Patel", "segment": "Enterprise"},
    ]


@mcp.tool()
def get_service_status() -> dict:
    """Return demo service health; no external system is contacted."""
    return {"service": "NexusAI demo CRM connector", "status": "simulated_ok"}


@mcp.resource("nexus://about")
def about() -> str:
    return (
        "NexusAI MCP demo server. Sample data only; no real customer system connected."
    )


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
