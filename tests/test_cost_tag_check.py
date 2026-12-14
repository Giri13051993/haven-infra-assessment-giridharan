"""
Write tests here proving:
  1. Happy path: running the check against fixtures/plan.json flags the resources that are
     missing `landlord_account_id` and passes the rest. Work out the right result for every
     entry in the fixture from the rules in scripts/cost_tag_check.py.
  2. Idempotency: running the check twice against the same plan file produces the same
     result both times, with no duplicated output.

Use a test double / your own in-memory plan dict where you don't need a real file on disk —
you don't need to shell out to the real script for every case.
"""
import pytest

from scripts.cost_tag_check import (
    check_plan,
    find_missing_tags,
)


EXPECTED = [
    "aws_lambda_function.mls_feed_sync",
    "aws_s3_bucket.listing_media",
    "aws_s3_bucket.scratch",
]


def test_fixture(capsys):
    result = check_plan("fixtures/plan.json")
    output = capsys.readouterr().out.splitlines()

    assert result == 1
    assert output == EXPECTED


def test_idempotency(capsys):
    first = check_plan("fixtures/plan.json")
    first_output = capsys.readouterr().out

    second = check_plan("fixtures/plan.json")
    second_output = capsys.readouterr().out

    assert first == second == 1
    assert first_output == second_output
    assert len(first_output.splitlines()) == 3


@pytest.mark.parametrize(
    "actions, after, should_fail",
    [
        (["create"], {"tags": {}}, True),
        (["update"], {"tags": None}, True),
        (["create"], {"tags": {
            "landlord_account_id": " "
        }}, True),
        (["create"], {"tags": {
            "landlord_account_id": "la-001"
        }}, False),
        (["create"], {
            "tags": {},
            "tags_all": {
                "landlord_account_id": "la-001"
            }
        }, False),
        (["create"], {
            "tags": {"landlord_account_id": "la-001"},
            "tags_all": {}
        }, True),
        (["delete", "create"], {"tags": {}}, True),
        (["delete"], None, False),
        (["no-op"], {"tags": {}}, False),
        (["read"], {"tags": {}}, False),
        (["create"], {"name": "example"}, False),
    ],
)
def test_generic_resource(actions, after, should_fail):
    plan = {
        "resource_changes": [
            {
                "address": "aws_example.new_resource",
                "type": "aws_example",
                "change": {
                    "actions": actions,
                    "after": after,
                },
            }
        ]
    }

    expected = (
        ["aws_example.new_resource"]
        if should_fail else []
    )

    assert find_missing_tags(plan) == expected


def test_duplicate_addresses():
    resource = {
        "address": "aws_example.duplicate",
        "change": {
            "actions": ["create"],
            "after": {"tags": {}},
        },
    }

    plan = {"resource_changes": [resource, resource]}

    assert find_missing_tags(plan) == [
        "aws_example.duplicate"
    ]
