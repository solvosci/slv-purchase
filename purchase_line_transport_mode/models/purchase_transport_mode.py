# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3.0 (https://www.gnu.org/licenses/lgpl-3.0.html)

from odoo import fields, models


class PurchaseTransportMode(models.Model):
    _name = "purchase.transport.mode"
    _description = "Purchase Transport Mode"
    _order = "name"

    name = fields.Char(required=True, translate=True)
    delay = fields.Integer(
        string="Transport Lead Time",
        help="Days added to the Expected Arrival of the purchase order lines "
        "that use this transport mode.",
    )
