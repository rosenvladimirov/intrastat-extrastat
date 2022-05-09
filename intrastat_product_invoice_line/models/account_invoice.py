# coding: utf-8
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models

import logging
_logger = logging.getLogger(__name__)


class AccountInvoiceLine(models.Model):
    _inherit = 'account.invoice.line'

    src_dest_country_id = fields.Many2one(
        comodel_name='res.country',
        string='Origin/Destination Country',
        # compute='_compute_intrastat_country',
        # store=True, compute_sudo=True,
        help="Destination country for dispatches. Origin country for "
        "arrivals.")

    # @api.multi
    # @api.depends('invoice_id.partner_shipping_id.country_id', 'invoice_id.partner_id.country_id')
    # def _compute_intrastat_country(self):
    #     for line in self:
    #         country = False
    #         if line.product_id.product_tmpl_id.origin_country_id:
    #             country = line.product_id.product_tmpl_id.origin_country_id
    #         # if not country:
    #         #     country = line.invoice_id.partner_shipping_id.country_id\
    #         #         or line.invoice_id.partner_id.country_id
    #         # if not country:
    #         #     country = line.invoice_id.company_id.country_id
    #         if country and not line.src_dest_country_id and country != line.invoice_id.company_id.country_id:
    #             line.src_dest_country_id = country.id
