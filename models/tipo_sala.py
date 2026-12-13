# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class Tipo_sala(models.Model):

    _name = 'rrhh_upo.tipo_sala'
    _description = 'Tipo de la sala'

    name = fields.Char(string='Nombre',required=True, size = 20, help='Rellene el nombre del tipo de sala')
    sNormativa = fields.Text('Normativa',size = 240)
    bAcceso_internet = fields.Boolean('Acceso a internet', default=False)
    bDigitalizada = fields.Boolean('Digitalizada', default=False)
    bClimatizada = fields.Boolean('Climatizada', default=False)
    bAdaptada = fields.Boolean('Adaptada', default=False)

    sala_id = fields.One2many('rrhh_upo.sala','tipo_sala_id',string='Sala')

    _sql_constraints = [('Tipo_sala_unico', 'unique(name)', 'El nombre debe ser unico')]

    def action_print_tipo_sala(self):
        self.ensure_one()
        report = self.env.ref('RRHH_UPO.action_rrhh_upo_tipo_sala_report', raise_if_not_found=False)
        if not report:
            report = self.env['ir.actions.report'].search(
                [('report_name', '=', 'RRHH_UPO.report_tipo_sala_template')], limit=1
            )
        if not report:
            raise UserError(
                "No se encontró la acción de informe 'RRHH_UPO.action_rrhh_upo_tipo_sala_report' "
                "ni un reporte con report_name='RRHH_UPO.report_tipo_sala_template'."
            )
        return report.report_action(self)