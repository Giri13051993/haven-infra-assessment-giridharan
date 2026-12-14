from pathlib import Path

from mcp.server.fastmcp import FastMCP

from scripts.cost_tag_check import (
    load_plan,
    find_missing_tags,
)


mcp = FastMCP("haven-cost-tag-check")

PLAN_ROOT = (
    Path(__file__).resolve().parents[1] / "fixtures"
).resolve()

MAX_FILE_SIZE = 5 * 1024 * 1024


@mcp.tool()
def check_plan(plan_path: str) -> dict:
    """Check a Terraform JSON plan for missing billing tags."""

    supplied = Path(plan_path)

    if supplied.is_absolute():
        path = supplied.resolve()
    else:
        path = (PLAN_ROOT.parent / supplied).resolve()

    if not path.is_relative_to(PLAN_ROOT):
        raise ValueError("Plan path is outside fixtures directory")

    if path.suffix.lower() != ".json":
        raise ValueError("Only JSON plan files are allowed")

    if not path.is_file():
        raise ValueError("Plan file does not exist")

    if path.stat().st_size > MAX_FILE_SIZE:
        raise ValueError("Plan file exceeds size limit")

    plan = load_plan(str(path))
    missing = find_missing_tags(plan)

    return {
        "passed": not missing,
        "missing_resource_addresses": missing,
        "missing_count": len(missing),
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
