# Copyright 2011-2017 Akretion (http://www.akretion.com)
# Copyright 2009-2018 Noviat (http://www.noviat.com)
# @author Alexis de Lattre <alexis.delattre@akretion.com>
# @author Luc de Meyer <info@noviat.com>

from odoo import fields, models, _


class IntrastatUnit(models.Model):
    _name = 'intrastat.unit'
    _description = 'Intrastat Supplementary Units'

    name = fields.Char(string='Name', required=True)
    description = fields.Char(string='Description', required=True)
    uom_id = fields.Many2one(
        comodel_name='product.uom', string='Regular UoM',
        help="Select the regular Unit of Measure of Odoo that corresponds "
        "to this Intrastat Supplementary Unit.")
    coeff_conversion = fields.Float("Coefficient of conversion", help="Coefficient of conversion between net weight in kg. and quantity by supplement")
    active = fields.Boolean(default=True)
