# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3.0 (https://www.gnu.org/licenses/lgpl-3.0.html)

from odoo import api, fields, models


class ProductSupplierinfo(models.Model):
    _inherit = "product.supplierinfo"

    manufacturing_delay = fields.Integer(
        string="Manufacturing Lead Time",
        help="Days the vendor needs to manufacture the product.",
    )

    @api.onchange("manufacturing_delay", "delay")
    def _onchange_manufacturing_delay_warning(self):
        if self.manufacturing_delay > self.delay:
            return {
                "warning": {
                    "title": self.env._("Manufacturing Lead Time"),
                    "message": self.env._(
                        "The Manufacturing Lead Time is longer than the Lead "
                        "Time: the suggested Manufacturing End Date will be "
                        "later than the expected shipping date."
                    ),
                }
            }
