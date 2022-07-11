from . import modules
from odoo import api, SUPERUSER_ID
import logging

_logger = logging.getLogger(__name__)


def post_init_hook(cr, registry):
    env = api.Environment(cr, SUPERUSER_ID, {})
    pickings = env['stock.picking'].search([])
    for picking in pickings:
        if picking.picking_type_code == 'outgoing':
            intrastat_ids = env['stock.picking.intrastat'].compute_intrastat_data(picking)
            # intrastat_ids = intrastat_ids._convert_to_write(intrastat_ids._cache())
            # _logger.info("INIT INTRASTAT %s" % intrastat_ids)
            picking.write({
                'intrastat_ids': intrastat_ids,
            })
