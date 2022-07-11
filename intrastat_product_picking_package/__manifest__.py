# Copyright 2022 Rosen Vladimirov, BioPrint Ltd.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    'name': 'Intrastat Product Picking Package',
    'summary': """
        Added information for weight by h.s. code in picking for using in delivery node""",
    'version': '11.0.1.0.0',
    'license': 'AGPL-3',
    'author': 'Rosen Vladimirov, BioPrint Ltd.,Odoo Community Association (OCA)',
    'website': 'https://github.com/rosenvladimirov/intrastat-extrastat',
    'depends': [
        'stock',
        'delivery',
        'product_harmonized_system',
        'stock_picking_invoice_link',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/stock_picking.xml',
    ],
    'demo': [
    ],
    "post_init_hook": "post_init_hook",
}
