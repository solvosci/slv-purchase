# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3.0 (https://www.gnu.org/licenses/lgpl-3.0.html)

from odoo import api, fields, models


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    transport_mode = fields.Selection(
        selection=[("sea", "SEA"), ("air", "AIR")],
        string="Transport Mode",
        help="Means of transport requested from the supplier for this line.",
    )
    manufacturing_date = fields.Date(
        string="Manufacturing End Date",
        compute="_compute_manufacturing_date",
        store=True,
        readonly=False,
        copy=False,
        help="Date the vendor is expected to finish manufacturing this line.",
    )

    @api.depends("product_id")
    def _compute_manufacturing_date(self):
        for line in self:
            delay = line.selected_seller_id.manufacturing_delay
            if delay:
                order_date = fields.Date.context_today(line, line.order_id.date_order)
                line.manufacturing_date = fields.Date.add(order_date, days=delay)
