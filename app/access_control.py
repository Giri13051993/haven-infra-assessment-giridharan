"""
B2, part 1 — implement can_access_screening_report().

Read README.md's domain model first. A ScreeningReport belongs to a Tenant, a Tenant belongs to
a Property, and a Property belongs to a LandlordAccount. A PropertyManager is scoped to exactly
one LandlordAccount.

Work out from that hierarchy which boundary actually gates access to a ScreeningReport.
"""
from app.models import (
    PropertyManager,
    ScreeningReport,
    Property,
    Tenant,
)


def can_access_screening_report(
    actor: PropertyManager,
    report: ScreeningReport,
    *,
    properties: list[Property],
    tenants: list[Tenant],
) -> bool:

    if not isinstance(actor, PropertyManager):
        return False

    if not actor.landlord_account_id:
        return False

    tenant = next(
        (t for t in tenants if t.id == report.tenant_id),
        None,
    )

    if tenant is None:
        return False

    property_record = next(
        (p for p in properties if p.id == tenant.property_id),
        None,
    )

    if property_record is None:
        return False

    return (
        actor.landlord_account_id
        == property_record.landlord_account_id
    )
