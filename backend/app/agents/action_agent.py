async def action_answer(question: str) -> str:
    # Read-only sample tools only. Never execute arbitrary user-provided code or SQL.
    return (
        "Action agent selected. Available demo MCP tools: list_sample_customers and get_service_status. Write actions require explicit approval and a least-privilege integration. Request: "
        + question
    )
