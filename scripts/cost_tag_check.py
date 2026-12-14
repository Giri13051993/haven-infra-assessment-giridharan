"""
B2, part 2 — implement the cost-tagging check.

Read fixtures/plan.json for the shape of a `terraform show -json` plan: a `resource_changes`
list, where each entry has a `type`, an `address`, and `change.after`.

Implement check_plan() so it:
  - Looks at every resource whose `change.actions` includes "create" or "update". A replace
    shows up as ["delete", "create"], so it counts. Skip everything else: "no-op", "read" and
    a pure "delete".
  - Only checks resources that can carry tags. An entry is taggable when `change.after` has a
    `tags` key (its value may be null or {}). An entry with no `tags` key, such as a lifecycle
    configuration, is not taggable and must not be flagged.
  - Reads a resource's effective tags from `tags_all` when that key is present, and from `tags`
    otherwise (provider default_tags only show up in `tags_all`).
  - Fails (returns a non-zero exit code) if the effective tags are missing `landlord_account_id`
    or it is blank. That tag identifies the real billing unit, per README.md's domain model —
    not whatever tag the resource happens to already carry.
  - Is idempotent: running this twice against the same plan file produces the same result,
    with no duplicate output and no flipped pass/fail.
  - Prints which specific resource address(es) are missing the tag.

Run manually: python scripts/cost_tag_check.py fixtures/plan.json
"""
import argparse
import json
import sys


REQUIRED_TAG = "landlord_account_id"


def find_missing_tags(plan: dict) -> list[str]:
    missing = set()

    for resource in plan["resource_changes"]:
        change = resource["change"]
        actions = change["actions"]

        if not {"create", "update"}.intersection(actions):
            continue

        after = change.get("after")

        if not isinstance(after, dict):
            continue

        if "tags" not in after:
            continue

        tags = after.get("tags_all", after.get("tags"))

        if tags is None:
            tags = {}

        if not isinstance(tags, dict):
            raise ValueError("Invalid effective tags")

        value = tags.get(REQUIRED_TAG)

        if not isinstance(value, str) or not value.strip():
            missing.add(resource["address"])

    return sorted(missing)


def load_plan(plan_path: str) -> dict:
    with open(plan_path, encoding="utf-8") as file:
        plan = json.load(file)

    if not isinstance(plan, dict):
        raise ValueError("Plan must be a JSON object")

    if not isinstance(plan.get("resource_changes"), list):
        raise ValueError("Invalid resource_changes")

    return plan


def check_plan(plan_path: str) -> int:
    try:
        plan = load_plan(plan_path)
        missing = find_missing_tags(plan)

    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Invalid plan: {error}", file=sys.stderr)
        return 2

    for address in missing:
        print(address)

    return 1 if missing else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("plan_path")
    args = parser.parse_args()

    sys.exit(check_plan(args.plan_path))
