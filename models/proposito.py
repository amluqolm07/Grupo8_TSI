# -*- coding: utf-8 -*-

import re
from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class Proposito(models.Model):
    _name = 'rrhh_upo.proposito'
    _description = 'Proposito de un lenguaje de programacion'

    name = fields.Char(string="Proposito", required=True)

    lenguaje_programacion_ids = fields.One2many('rrhh_upo.lenguaje_programacion', 'proposito_id', string="Lenguajes de Programación", required=True)

    _sql_constraints = [
        ('name_uniq', 'UNIQUE(name)', 'Ya existe un proposito con ese nombre.')]