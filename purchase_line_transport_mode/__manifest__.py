# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3.0 (https://www.gnu.org/licenses/lgpl-3.0.html)
{
    "name": "Purchase Line Transport Mode",
    "summary": "Indicate the transport mode and the manufacturing end date for "
    "each purchase order line",
    "version": "19.0.1.0.0",
    "category": "Purchase",
    "author": "Solvos",
    "website": "https://github.com/solvosci/slv-purchase",
    "license": "LGPL-3",
    "depends": ["purchase"],
    "data": [
        "security/ir.model.access.csv",
        "views/purchase_transport_mode_views.xml",
        "views/product_supplierinfo_views.xml",
        "views/purchase_order_views.xml",
        "report/purchase_reports.xml",
    ],
    "installable": True,
}
