# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _
from odoo.addons import decimal_precision as dp


class StockMoveLine(models.Model):
    _inherit = "stock.move.line"

    weight = fields.Float('Done', default=0.0, digits=dp.get_precision('Stock Weight'), copy=False)

    @api.onchange('weight')
    @api.depends('product_id', 'product_uom_id', 'ordered_qty')
    def onchange_weight(self):
        if self.weight and self.ordered_qty:
            coef = self.product_id.weight > 0.0 and 2 or 1
            self.product_id.weight = (self.product_id.weight + (self.weight/self.ordered_qty))/coef
