# Copyright 2022 Rosen Vladimirov, BioPrint Ltd.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    'name': 'Intrastat Product Invoice Line',
    'summary': """
        Added column in invoice line for country origin""",
    'version': '11.0.1.0.0',
    'license': 'AGPL-3',
    'author': 'Rosen Vladimirov, BioPrint Ltd.,Odoo Community Association (OCA)',
    'website': 'https://github.com/rosenvladimirov/intrastat-extrastat',
    'depends': [
        'account',
        'intrastat_product',
    ],
    'data': [
        'views/account_invoice.xml',
    ],
    'demo': [
    ],
}
