# -*- coding: utf-8 -*-

import re
from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class Requisito(models.Model):
    _name = 'rrhh_upo.requisito'
    _description = 'Requisito de una oferta'

    name = fields.Char(string="Nombre", required=True)
    motivo = fields.Text(string="Motivo", help='Explica por qué es necesario este requisito para la oferta.')

    oferta_empleo_id = fields.Many2one('rrhh_upo.oferta_empleo',string="Oferta de Empleo",required=True)
    aptitud_ids = fields.One2many('rrhh_upo.requisito_aptitud', 'requisito_id', string="Aptitudes REQUERIDAS para el empleo")
    lenguaje_programacion_ids = fields.One2many('rrhh_upo.requisito_lenguaje_programacion', 'requisito_id', string="Lenguajes de programación REQUERIDOS para el empleo")
    titulo_idioma_ids = fields.One2many('rrhh_upo.requisito_titulo_idioma', 'requisito_id', string="Títulos de idioma REQUERIDOS para el empleo")
    titulo_academico_ids = fields.One2many('rrhh_upo.requisito_titulo_academico', 'requisito_id', string="Títulos académicos REQUERIDOS para el empleo")

    _sql_constraints = [
        ('name_oferta_uniq', 'UNIQUE(name, oferta_empleo_id)', 'Ya existe un requisito con ese nombre en la oferta.')]

    @api.constrains('name', 'oferta_empleo_id')
    def _check_nombre_repetido(self):
        for record in self:
            otros = self.search([('id', '!=', record.id)]).mapped('name')
            for o in otros:
                if o.strip().lower() == record.name.strip().lower():
                    raise ValidationError("Ya existe un requisito con ese nombre.")

    @api.constrains('name')
    def _check_nombre_formato(self):
        for record in self:
            nombre = (record.name or "").strip()
            if not re.match(r"^[A-Za-z].{1,10}$", nombre):
                raise ValidationError("El nombre debe empezar por letra y tener entre 2 y 10 caracteres.")

    @api.constrains('motivo')
    def _check_motivo(self):
        for record in self:
            motivo = (record.motivo or "").strip()
            if motivo and not 10 <= len(motivo) <= 500:
                raise ValidationError("El motivo debe tener entre 10 y 500 caracteres.")

    @api.constrains('oferta_empleo_id')
    def _check_max_oferta(self):
        for record in self:
            if self.search_count([('oferta_empleo_id', '=', record.oferta_empleo_id.id)]) > 21:
                raise ValidationError("Una oferta no puede tener más de 21 requisitos.")

    @api.constrains('name', 'aptitud_ids', 'lenguaje_programacion_ids', 'titulo_idioma_ids', 'titulo_academico_ids')
    def _check_contenido(self):
        for record in self:
            if not (record.aptitud_ids or record.lenguaje_programacion_ids
                    or record.titulo_idioma_ids or record.titulo_academico_ids):
                raise ValidationError("El requisito debe exigir al menos una aptitud, lenguaje o título.")

    @api.constrains('lenguaje_programacion_ids')
    def _check_max_lenguajes(self):
        for record in self:
            if len(record.lenguaje_programacion_ids) > 5:
                raise ValidationError("Un requisito no puede pedir más de 5 lenguajes.")
            for lenguaje in record.lenguaje_programacion_ids:
                if len(lenguaje.requisito_ids) > 30:
                    raise ValidationError(f"{lenguaje_programacion_ids.lenguaje_programacion_id.name} no puede estar en más de 30 requisitos.")

    @api.constrains('aptitud_ids')
    def _check_max_aptitudes(self):
        for record in self:
            if len(record.aptitud_ids) > 10:
                raise ValidationError("Un requisito no puede pedir más de 10 aptitudes.")

    def action_quitar_titulos(self):
        for record in self:
            record.write({'titulo_idioma_ids': [(5, 0, 0)],
                        'titulo_academico_ids': [(5, 0, 0)]})

    def action_print_requisito(self):
        self.ensure_one()
        report = self.env.ref('rrhh_upo.rrhh_upo_requisito_report', raise_if_not_found=False)
        if not report:
            report = self.env['ir.actions.report'].search(
                [('report_name', '=', 'rrhh_upo.rrhh_upo_requisito_template')], limit=1
            )
        if not report:
            raise UserError(
                "No se encontró la acción de informe 'rrhh_upo.rrhh_upo_requisito_report' "
                "ni un reporte con report_name='rrhh_upo.rrhh_upo_requisito_template'."
            )
        return report.report_action(self)