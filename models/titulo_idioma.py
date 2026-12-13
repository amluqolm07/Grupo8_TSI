    # -*- coding: utf-8 -*-

import re
from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class TituloIdioma(models.Model):
    _name = 'rrhh_upo.titulo_idioma'
    _description = 'Título de idioma'

    idioma = fields.Char(string="Idioma",required=True)
    academia = fields.Char(string="Academia",required=True)
    requisito_ids = fields.One2many('rrhh_upo.requisito_titulo_idioma', 'titulo_idioma_id', string="Requisitos que lo incluyen")
    nivel_id = fields.Many2one('rrhh_upo.nivel',string="Nivel", required=True)

    _sql_constraints = [
        ('idioma_academia_nivel_uniq', 'UNIQUE(idioma, academia, nivel_id)', 'Ya existe un título de ese idioma, academia y nivel.')]

    @api.constrains('idioma', 'academia', 'nivel_id')
    def _check_titulo_repetido(self):
        for record in self:
            otros = self.search([('id', '!=', record.id), ('nivel_id', '=', record.nivel_id.id), 
                                ('idioma', '=', record.idioma), ('academia', '=', record.academia)])
            if otros:
                raise ValidationError("Ya existe un título de ese idioma, academia y nivel.")

    @api.constrains('idioma')
    def _check_idioma_formato(self):
        for record in self:
            idioma = (record.idioma or "").strip()
            if not re.match(r"^[A-Za-z][A-Za-z ]{2,14}$", idioma):
                raise ValidationError("El idioma debe empezar por letra, solo letras y espacios, entre 3 y 15 caracteres.")

    @api.constrains('academia')
    def _check_academia_formato(self):
        for record in self:
            academia = (record.academia or "").strip()
            if not re.match(r"^[A-Za-z].{2,59}$", academia):
                raise ValidationError("La academia debe empezar por letra y tener entre 3 y 60 caracteres.")

    @api.constrains('idioma')
    def _check_max_por_idioma(self):
        for record in self:
            if self.search_count([('idioma', '=', record.idioma)]) > 20:
                raise ValidationError("No puede haber más de 20 títulos del mismo idioma.")

    @api.constrains('requisito_ids')
    def _check_max_requisitos(self):
        for record in self:
            if len(record.requisito_ids) > 30:
                raise ValidationError("Un título de idioma no puede estar en más de 30 requisitos.")

    @api.onchange('nivel_id')
    def _onchange_nivel_id(self):
        if self.requisito_ids:
            return {'warning': {
                'title': 'Cambio de nivel',
                'message': f"Este título está en {len(self.requisito_ids)} requisito(s)."}
                }

    def action_quitar_requisitos(self):
        for record in self:
            record.write({'requisito_ids': [(5, 0, 0)]})

    def action_print_titulo_idioma(self):
        self.ensure_one()
        report = self.env.ref('rrhh_upo.rrhh_upo_titulo_idioma_report', raise_if_not_found=False)
        if not report:
            report = self.env['ir.actions.report'].search(
                [('report_name', '=', 'rrhh_upo.rrhh_upo_titulo_idioma_template')], limit=1
            )
        if not report:
            raise UserError(
                "No se encontró la acción de informe 'rrhh_upo.rrhh_upo_titulo_idioma_report' "
                "ni un reporte con report_name='rrhh_upo.rrhh_upo_titulo_idioma_template'."
            )
        return report.report_action(self)
