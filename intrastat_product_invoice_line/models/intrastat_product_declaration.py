# coding: utf-8
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _

import logging
_logger = logging.getLogger(__name__)


class IntrastatProductDeclaration(models.Model):
    _inherit = 'intrastat.product.declaration'

    def _get_product_origin_country(self, inv_line):
        res = super(IntrastatProductDeclaration, self)._get_product_origin_country(inv_line)
        if inv_line.src_dest_country_id:
            res = inv_line.src_dest_country_id
        return res
