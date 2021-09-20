# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, tools, _

import logging
_logger = logging.getLogger(__name__)


class AccountInvoice(models.Model):
    _inherit = "account.invoice"

    @api.multi
    def _group_by_local_code(self):
        for inv in self:
            res = []
            local_code = {}
            round_curr = self.company_currency_id.round
            for line in inv.invoice_line_ids:
                if not local_code.get(line.local_code):
                    local_code[line.local_code] = {'amount_company_currency': 0.0}
                if not local_code[line.local_code].get(self.src_dest_country_id) and line.product_id.product_tmpl_id.origin_country_id:
                    local_code[line.local_code][self.src_dest_country_id] = {'amount_company_currency': 0.0}
                if line.product_id.product_tmpl_id.origin_country_id:
                    local_code[line.local_code][self.src_dest_country_id]['amount_company_currency'] += round_curr(line.price_subtotal_signed)
                local_code[line.local_code]['amount_company_currency'] += round_curr(line.price_subtotal_signed)
        return res

class AccountInvoiceLine(models.Model):
    _inherit = "account.invoice.line"

    local_code = fields.Char("Intrastat code", compute="_get_local_code")

    @api.depends('product_id')
    def _get_local_code(self):
        for record in self:
            if record.product_id.type == 'service':
                record.local_code = False
            else:
                if record.product_id.hs_code_id:
                    record.local_code = record.product_id.hs_code_id.local_code
                elif record.product_id.hs_code_categ_id:
                    record.local_code = record.product_id.hs_code_categ_id.local_code
                else:
                    record.local_code = False
