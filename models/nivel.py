# -*- coding: utf-8 -*-
from odoo import models, fields, api
class Nivel(models.Model):
    _name = 'rrhh_upo.nivel'
    _description = 'Nivel de un título de idioma'

    nivel = fields.Selection([('A1', 'A1'), ('A2', 'A2'),
                            ('B1', 'B1'), ('B2', 'B2'),
                            ('C1', 'C1'), ('C2', 'C2')],"Nivel",required=True)

    titulo_idioma_ids = fields.One2many('rrhh_upo.titulo_idioma', 'nivel_id', string="Títulos de Idioma", required=True)