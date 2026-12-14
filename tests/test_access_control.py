"""
Write tests here proving:
  1. A PropertyManager scoped to la-001 (pm-001) is DENIED access to la-002's tenant's
     screening report (rep-002).
  2. The same PropertyManager (pm-001) IS allowed access to their own account's screening
     report (rep-001).

Use the `property_managers`, `properties`, `tenants`, and `screening_reports` fixtures from
conftest.py — don't re-invent the seed data here.
"""
import pytest

from app.access_control import can_access_screening_report


@pytest.mark.parametrize(
    "report_index, expected",
    [
        (0, True),
        (1, False),
        (2, True),
    ],
)
def test_account_access(
    property_managers,
    screening_reports,
    properties,
    tenants,
    report_index,
    expected,
):
    assert can_access_screening_report(
        property_managers[0],
        screening_reports[report_index],
        properties=properties,
        tenants=tenants,
    ) is expected


def test_missing_tenant(
    property_managers,
    screening_reports,
    properties,
):
    assert not can_access_screening_report(
        property_managers[0],
        screening_reports[0],
        properties=properties,
        tenants=[],
    )


def test_missing_property(
    property_managers,
    screening_reports,
    tenants,
):
    assert not can_access_screening_report(
        property_managers[0],
        screening_reports[0],
        properties=[],
        tenants=tenants,
    )
