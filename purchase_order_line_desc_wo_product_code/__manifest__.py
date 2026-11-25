# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3 - See http://www.gnu.org/licenses/lgpl-3.0.html
{
    "name": "Purchase Order Line Description Without Product Code",
    "summary": """
        Avoid duplicated product codes in purchase order line descriptions
    """,
    "author": "Solvos",
    "license": "LGPL-3",
    "version": "19.0.1.0.0",
    "category": "Purchase",
    "website": "https://github.com/solvosci/slv-purchase",
    "depends": [
        "purchase",
    ],
    "data": [
        "views/purchase_order_views.xml",
    ],
    "installable": True,
}
