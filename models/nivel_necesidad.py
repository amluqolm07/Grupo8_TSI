from odoo import models, fields

class NivelNecesidad(models.AbstractModel):
    _name = 'rrhh_upo.nivel_necesidad'
    _description = 'Campo comun de las relaciones de requisito'

    requisito_id = fields.Many2one(
        'rrhh.requisito', required=True)
    nivel_necesidad = fields.Selection([
        ('obligatorio', 'Obligatorio'),
        ('deseable', 'Deseable'),
    ], required=True)


class RequisitoAptitud(models.Model):
    _name = 'rrhh_upo.requisito_aptitud'
    _inherit = 'rrhh_upo.nivel_necesidad'

    aptitud_id = fields.Many2one(
        'rrhh.aptitud', required=True)

    _sql_constraints = [
        ('uniq_requisito_aptitud', 'unique(requisito_id, aptitud_id)',
        'Esa aptitud ya está en el requisito.'),
    ]

class RequisitoLenguajeProgramacion(models.Model):
    _name = 'rrhh_upo.requisito_lenguaje_programacion'
    _inherit = 'rrhh_upo.nivel_necesidad'

    lenguaje_programacion_id = fields.Many2one(
        'rrhh.lenguaje_programacion', required=True)

    _sql_constraints = [
        ('uniq_requisito_lenguaje', 'unique(requisito_id, lenguaje_programacion_id)',
        'Ese lenguaje ya está en el requisito.'),
    ]

class RequisitoTituloIdioma(models.Model):
    _name = 'rrhh_upo.requisito_titulo_idioma'
    _inherit = 'rrhh_upo.nivel_necesidad'

    titulo_idioma_id = fields.Many2one(
        'rrhh.titulo_idioma', required=True)

    _sql_constraints = [
        ('uniq_requisito_titulo_idioma', 'unique(requisito_id, titulo_idioma_id)',
        'Ese título de idioma ya está en el requisito.'),
    ]

class RequisitoTituloAcademico(models.Model):
    _name = 'rrhh_upo.requisito_titulo_academico'
    _inherit = 'rrhh_upo.nivel_necesidad'

    titulo_academico_id = fields.Many2one(
        'rrhh.titulo_academico', required=True)

    _sql_constraints = [
        ('uniq_requisito_titulo_academico', 'unique(requisito_id, titulo_academico_id)',
        'Ese título académico ya está en el requisito.'),
    ]