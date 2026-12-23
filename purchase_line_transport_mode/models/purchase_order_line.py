# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3.0 (https://www.gnu.org/licenses/lgpl-3.0.html)

from dateutil.relativedelta import relativedelta

from odoo import api, fields, models


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    transport_mode_id = fields.Many2one(
        comodel_name="purchase.transport.mode",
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

    @api.model
    def _get_date_planned(self, seller, po=False):
        date_planned = super()._get_date_planned(seller, po=po)
        return date_planned + relativedelta(days=self.transport_mode_id.delay)

    @api.onchange("transport_mode_id")
    def _onchange_transport_mode_id(self):
        self.date_planned = self._get_date_planned(self.selected_seller_id)

    def write(self, vals):
        res = super().write(vals)
        if "transport_mode_id" in vals and "date_planned" not in vals:
            for line in self:
                line.date_planned = line._get_date_planned(line.selected_seller_id)
        return res

    @api.onchange("manufacturing_date", "date_planned")
    def _onchange_manufacturing_date_warning(self):
        if (
            self.manufacturing_date
            and self.date_planned
            and self.manufacturing_date
            > fields.Date.context_today(self, self.date_planned)
        ):
            return {
                "warning": {
                    "title": self.env._("Manufacturing End Date"),
                    "message": self.env._(
                        "The Manufacturing End Date is later than the Expected "
                        "Arrival."
                    ),
                }
            }
