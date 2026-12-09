# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError

class MatriculaContieneAsignatura(models.Model):
    _name = 'rrhh_upo.matricula_contiene_asignatura'
    _description = 'Matrícula contiene asignatura'

    nota = fields.Float('Nota')
    # añadir atributo superada que es un auto-calculado que indica si la asignatura ha sido superada o no (nota >= 5)
    
    asignatura_id = fields.Many2one("rrhh_upo.asignatura", string="Asignatura")
    matricula_id = fields.Many2one("rrhh_upo.matricula", string="Matrícula")
    
    _sql_constraints = [
        ('asignatura_unica_por_matricula', 'UNIQUE(matricula_id, asignatura_id)',
         'Esta asignatura ya está en la matrícula.'),
    ]

    @api.constrains('nota')
    def _check_nota(self):
        for record in self:
            if record.nota < 0 or record.nota > 10:
                raise ValidationError("La nota debe estar entre 0 y 10.")
