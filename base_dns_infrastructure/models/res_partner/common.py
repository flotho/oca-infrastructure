# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    domain_zone_ids = fields.One2many(
        string="Domain Zones",
        comodel_name="dns.domain_zone",
        inverse_name="invoice_partner_id",
    )
    domain_zone_count = fields.Integer(compute="_compute_dns_count")

    domain_record_ids = fields.One2many(
        string="Domain Records",
        comodel_name="dns.record",
        inverse_name="invoice_partner_id",
    )

    domain_record_count = fields.Integer(compute="_compute_dns_count")

    def _compute_dns_count(self):
        for part in self:
            part.domain_zone_count = len(part.domain_zone_ids)
            part.domain_record_count = len(part.domain_record_ids)
