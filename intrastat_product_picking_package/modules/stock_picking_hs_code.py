# coding: utf-8
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models

import logging

_logger = logging.getLogger(__name__)


class Picking(models.Model):
    _inherit = "stock.picking"

    intrastat_ids = fields.One2many('stock.picking.intrastat', 'picking_id', 'Intrastat information')

    def put_in_pack(self):
        res = super(Picking, self).put_in_pack()
        for record in self:
            if record.picking_type_code == 'outgoing':
                record.write({'intrastat_ids': self.env['stock.picking.intrastat'].compute_intrastat_data(record)})
        return res

    @api.multi
    def get_hs_code(self):
        for picking_id in self:
            intrastat_ids = self.env['stock.picking.intrastat'].compute_intrastat_data(picking_id)
            picking_id.write({
                'intrastat_ids': intrastat_ids,
            })


class StockQuantPackage(models.Model):
    _inherit = "stock.quant.package"

    @api.onchange('shipping_weight')
    def onchange_shipping_weight(self):
        self.ensure_one()
        if self.env.context.get('picking_id'):
            picking_id = self.env['stock.picking'].browse(self.env.context['picking_id'])
            intrastat_ids = self.env['stock.picking.intrastat'].compute_intrastat_data(picking_id)
            picking_id.write({
                'intrastat_ids': intrastat_ids,
            })


class AccountInvoiceLine(models.Model):
    _name = 'stock.picking.intrastat'
    _description = 'Picking intrastat information'
    _order = "hs_code"

    hs_code_id = fields.Many2one(
        comodel_name='hs.code',
        string='Intrastat Code', ondelete='restrict')
    hs_code = fields.Char('H.S. Local code', related='hs_code_id.local_code', store=True)
    weight = fields.Float('Net Weight')
    gross_weight = fields.Float('Gross Weight')
    picking_id = fields.Many2one('stock.picking', 'Stock picking', ondelete='cascade', index=True)

    @api.multi
    def compute_intrastat_data(self, picking_id):
        # Delete non-manual intrastat lines
        self._cr.execute("DELETE FROM stock_picking_intrastat WHERE picking_id=%s", (picking_id.id,))
        if self._cr.rowcount:
            self.invalidate_cache()
        hs_code = {}
        for line in picking_id.move_lines:
            product_id = line.product_id
            product_uom = line.product_uom
            hs_code_id = product_id.get_hs_code_recursively()
            if not hs_code.get(hs_code_id):
                hs_code[hs_code_id] = [0.0, 0.0]
            _logger.info("LINE %s:%s:%s:%s" % (product_id, hs_code_id, hs_code[hs_code_id][0], product_uom))
            weight = product_id.weight
            hs_code[hs_code_id][0] += line.product_uom._compute_quantity(line.quantity_done, product_id.uom_id) * weight

            for move_line in line.move_line_ids:
                shipping_weight = move_line.package_id.shipping_weight
                package_weight = move_line.package_id.weight
                if shipping_weight != 0 and package_weight != 0:
                    hs_code[hs_code_id][1] += shipping_weight * (package_weight / shipping_weight)
                    if move_line.product_id and not move_line.result_package_id:
                        hs_code[hs_code_id][1] += move_line.product_uom_id. \
                                                      _compute_quantity(move_line.qty_done,
                                                                        move_line.product_id.uom_id) * package_weight

        intrastat_ids = []
        for hs_code_id, line in hs_code.items():
            intrastat_ids.append((0, False, {
                'hs_code_id': hs_code_id.id,
                'hs_code': hs_code_id.local_code,
                'weight': line[0],
                'gross_weight': line[1],
                'picking_id': picking_id.id,
            }))
        return intrastat_ids

    def get_hs_code(self):
        hs_code = {}
        picking_ids = []
        if self._context.get('invoice_id'):
            invoice_ids = self.env['account.invoice'].browse(self._context['invoice_id'])
            picking_ids = invoice_ids.mapped('picking_ids')
        if self._context.get('active_model') == 'stock.picking' and self._context.get('picking_id'):
            picking_ids = self.env['stock.picking'].browse(self._context['picking_id'])
        if not picking_ids:
            picking_ids = self.mapped('picking_id')
        # _logger.info("PICKING %s:%s" % (picking_ids, self._context))
        for line in picking_ids:
            for intrastat in line.intrastat_ids:
                hs_code_id = intrastat.hs_code_id
                if not hs_code.get(hs_code_id):
                    hs_code[hs_code_id] = [0.0, 0.0]
                hs_code[hs_code_id][0] = intrastat.gross_weight
                hs_code[hs_code_id][1] = intrastat.weight
        return hs_code
