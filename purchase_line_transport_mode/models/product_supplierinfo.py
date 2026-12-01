# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3.0 (https://www.gnu.org/licenses/lgpl-3.0.html)

from odoo import fields, models


class ProductSupplierinfo(models.Model):
    _inherit = "product.supplierinfo"

    manufacturing_delay = fields.Integer(
        string="Manufacturing Lead Time",
        help="Days the vendor needs to manufacture the product.",
    )
