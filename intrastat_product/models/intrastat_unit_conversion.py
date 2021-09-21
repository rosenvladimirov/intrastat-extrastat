# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models, _


class IntrastatUnitConversion(models.Model):
    _name = 'intrastat.unit.conversion'
    _description = 'Intrastat Coefficient of conversion'

    hs_code_id = fields.Many2one('hs.code', string='H.S. Code', ondelete='restrict', index=True)
    intrastat_unit_id = fields.Many2one(comodel_name='intrastat.unit', string='Intrastat Supplementary Unit',
                                        ondelete='restrict', index=True)
    coeff_unit_to_supplement = fields.Float("Coefficient of conversion",
                                            help="Coefficient of conversion between net weight in kg. and quantity by supplement")
    coeff_unit_to_euro = fields.Float("Coefficient EURO",
                                      help="Coefficient of conversion between net weight in kg. and value in euro")

    def _get_coeff(self, hs_code_id, intrastat_unit_id):
        res = self.search([('hs_code_id', '=', hs_code_id), ('intrastat_unit_id', '=', intrastat_unit_id)])
        if res:
            return self.coeff_unit_to_supplement, self.coeff_unit_to_euro
        else:
            return 1.0, 1.0
