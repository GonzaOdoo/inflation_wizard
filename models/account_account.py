from odoo import models, fields, api, Command, _
from odoo.exceptions import UserError
from datetime import datetime, timedelta
import logging

_logger = logging.getLogger(__name__)
class AccountAccount(models.Model):
    _inherit ='account.account'

    is_monetary = fields.Boolean(string='Monetaria')