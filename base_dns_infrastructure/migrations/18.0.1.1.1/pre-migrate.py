# Copyright 2025 Tecnativa - Víctor Martínez
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from openupgradelib import openupgrade

from odoo.tools.sql import column_exists

RENAME_MAP = {
    "dns_domain_zone": [
        ("owner_partner_id", "invoice_partner_id"),
        ("renew_date", "renewal_date")
        ],
    "dns_record": [("owner_partner_id", "invoice_partner_id")],
}


@openupgrade.migrate()
def migrate(env, version):
    """Rename the column to keep the old value."""
    openupgrade.rename_columns(env.cr, RENAME_MAP)
