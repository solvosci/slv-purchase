# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License AGPL-3.0 (https://www.gnu.org/licenses/agpl-3.0.html)

from odoo import api, fields, models


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    supplier_date_planned = fields.Datetime(store=True, readonly=False)

    @api.onchange("supplier_date_planned")
    def _onchange_supplier_date_planned(self):
        seller = self.selected_seller_id
        if self.supplier_date_planned and seller:
            self.date_planned = fields.Datetime.add(
                self.supplier_date_planned, days=seller.transport_delay
            )
