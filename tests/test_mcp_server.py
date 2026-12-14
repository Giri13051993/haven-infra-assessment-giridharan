import pytest

from mcp_server.server import check_plan


def test_mcp_check_plan():
    result = check_plan("fixtures/plan.json")

    assert result["passed"] is False

    assert result["missing_count"] == 3

    assert result["missing_resource_addresses"] == [
        "aws_lambda_function.mls_feed_sync",
        "aws_s3_bucket.listing_media",
        "aws_s3_bucket.scratch",
    ]


def test_mcp_path_traversal():
    with pytest.raises(ValueError):
        check_plan("fixtures/../requirements.txt")
