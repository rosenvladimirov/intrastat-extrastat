# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _


class Picking(models.Model):
    _inherit = "stock.picking"

    @api.multi
    def action_done(self):
        ret = super(Picking, self).action_done()
        for pick in self:
            for move_line in pick.move_line_ids:
                if move_line.weight and move_line.qty_done != 0.0:
                    coef = self.product_id.weight > 0.0 and 2 or 1
                    move_line.product_id.weight = (move_line.product_id.weight + (move_line.weight / move_line.qty_done)) / coef
        return ret
