# See LICENSE file for full copyright and licensing details.

from odoo import fields, models, api, _


class SaleOrder(models.Model):
    _inherit = 'sale.order.line'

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
