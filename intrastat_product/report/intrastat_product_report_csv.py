# Copyright 2009-2018 Noviat
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

import logging
import csv

from odoo import api, fields, models, _
from odoo.tools.translate import translate, _

_logger = logging.getLogger(__name__)


IR_TRANSLATION_NAME = 'intrastat.product.report'


class IntrastatProductDeclarationXlsx(models.AbstractModel):
    _name = 'report.intrastat_product.product_declaration_csv'
    _inherit = 'report.report_csv.abstract'

    def _(self, src):
        lang = self.env.context.get('lang', 'en_US')
        val = translate(
            self.env.cr, IR_TRANSLATION_NAME, 'report', lang, src) or src
        return val

    def generate_csv_report(self, writer, data, declaration):
        writer.writeheader()
        for obj in declaration:
            writer.writerow({
                'hs_code': obj.hs_code_id.local_code,
                'country': obj.src_dest_country_id.code,
                'transaction': obj.transaction_id.code,
                'transport': obj.transport_id.code,
                'weight': obj.weight,
                'supplementary_units_quantity': obj.suppl_unit_qty,
                'value': obj.amount_company_currency,
            })

    def csv_report_options(self):
        res = super().csv_report_options()
        res['fieldnames'].append('hs_code')
        res['fieldnames'].append('country')
        res['fieldnames'].append('transaction')
        res['fieldnames'].append('transport')
        res['fieldnames'].append('weight')
        res['fieldnames'].append('supplementary_units_quantity')
        res['fieldnames'].append('value')
        res['delimiter'] = ';'
        res['quoting'] = csv.QUOTE_ALL
        return res
