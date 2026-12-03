# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError
from datetime import timedelta

class Sesion(models.Model):

    _name = 'rrhh_upo.sesion'
    _description = 'Sesion'
  
    name = fields.Char(string='id', size=7, required=True, help='Rellene el id de la sesion (7 carácteres)')
    dFecha_hora_inicio = fields.Datetime('Fecha y hora de inicio',required=True)
    fDuracion = fields.Float(string='Duración (h)', default = 1,required=True)
    sIncidencias = fields.Text("Incidencias",size = 240)
    iAsistentes_previstos = fields.Integer("Asistentes previstos",required=True)
    iAsistentes_reales = fields.Integer("Asistentes reales")
    bGrabada = fields.Boolean('Sesion grabada', default=False)
    sEstado = fields.Selection([
            ('pendiente','Pendiente'),
            ('finalizada','Finalizada'),
            ('cancelada','Cancelada'),
        ],'Estado')


    dFecha_hora_final = fields.Datetime('Fecha y hora en la que acaba la sesion', compute='_calcular_fecha_hora_final', store=True)
    sala_id = fields.Many2one('rrhh_upo.sala',string='Sala')
    pdi_id = fields.Many2one('rrhh_upo.pdi',string='PDI')
    asignatura_id = fields.Many2one('rrhh_upo.asignatura',string='Asignatura')
    alumno_ids = fields.Many2many('rrhh_upo.alumno',string='Alumno')
    tipo_sesion_id = fields.Many2one('rrhh_upo.tipo_sesion',string='Tipo de la sesion')

    _sql_constraints = [('Sesion_unica', 'unique(name)', 'El id de la sesion debe ser unico')]

    #Final = inicio + duración
    @api.depends('dFecha_hora_inicio','fDuracion')
    def _calcular_fecha_hora_final(self):
        for record in self:
            if record.fDuracion and record.dFecha_hora_inicio:
                record.dFecha_hora_final = record.dFecha_hora_inicio + timedelta(hours=record.fDuracion)
            else:
                record.dFecha_hora_final = False

    #No puede durar menos de 0 horas
    @api.constrains('fDuracion')
    def _check_duracion_positiva(self):
        for record in self:
            if record.fDuracion <= 0:
                raise ValidationError('La duración de la sesión debe ser un valor positivo')

    #Ninguna asistencia menor a 0
    @api.constrains('iAsistentes_previstos', 'iAsistentes_reales')
    def _check_asistentes(self):
        for record in self:
            if record.iAsistentes_previstos and record.iAsistentes_previstos < 0:
                raise ValidationError('Los asistentes previstos no pueden ser negativos')
            if record.iAsistentes_reales and record.iAsistentes_reales < 0:
                raise ValidationError('Los asistentes reales no pueden ser negativos')

    #No puede terminar sin saber cuantos han ido
    @api.constrains('sEstado', 'iAsistentes_reales')
    def _check_asistentes_finalizada(self):
        for record in self:
            if record.sEstado == 'finalizada' and record.iAsistentes_reales is None:
                raise ValidationError('Debe indicar el número de asistentes reales si la sesión ha finalizado')

    #No ocurre fuera del horario de la sala
    @api.onchange('sala_id', 'dFecha_hora_inicio', 'dFecha_hora_final')
    def _onchange_horario_sala(self):
        for record in self:
            if record.sala_id and record.dFecha_hora_inicio and record.dFecha_hora_final:
                inicio = record.dFecha_hora_inicio
                fin = record.dFecha_hora_final
                # .replace pone a cero hora, min, seg y microseg del mismo día para restarlo y obtener las horas transcurridas desde medianoche
                hora_inicio = (inicio - inicio.replace(hour=0, minute=0, second=0, microsecond=0)).total_seconds() / 3600.0
                hora_fin = (fin - fin.replace(hour=0, minute=0, second=0, microsecond=0)).total_seconds() / 3600.0

                for sala in record.sala_id:
                    if hora_inicio < sala.fHora_apertura or hora_fin > sala.fHora_cierre:
                        return {
                            'warning': {
                                'title': 'Horario fuera del rango de la sala',
                                'message': 'La cita está fuera del horario de apertura y cierre de la sala.',
                            }
                        }

    # No coinciden en la misma sala en el mismo intervalo de tiempo entrevista, cita o sesión
    @api.onchange('sala_id', 'dFecha_hora_inicio', 'dFecha_hora_final')
    def _onchange_solapamiento_sala(self):
        for record in self:
            if record.sala_id and record.dFecha_hora_inicio and record.dFecha_hora_final:
                for sesion in record.sala_id.sesion_id:
                    if sesion.id != record.id and sesion.dFecha_hora_inicio and sesion.dFecha_hora_final:
                        if sesion.dFecha_hora_inicio < record.dFecha_hora_final and sesion.dFecha_hora_final > record.dFecha_hora_inicio:
                            return {
                                'warning': {
                                    'title': 'Posible solapamiento de sala',
                                    'message': 'La sala ya está ocupada por otra sesión en ese intervalo de tiempo.',
                                }
                            }

                for cita in record.sala_id.cita_id:
                    if cita.dFecha_hora_cita and cita.dFecha_hora_fin:
                        if cita.dFecha_hora_cita < record.dFecha_hora_final and cita.dFecha_hora_fin > record.dFecha_hora_inicio:
                            return {
                                'warning': {
                                    'title': 'Posible solapamiento de sala',
                                    'message': 'La sala ya está ocupada por una cita en ese intervalo de tiempo.',
                                }
                            }

                for entrevista in record.sala_id.entrevista_id:
                    if entrevista.dFecha_hora_inicio and entrevista.dFecha_hora_fin:
                        if entrevista.dFecha_hora_inicio < record.dFecha_hora_final and entrevista.dFecha_hora_fin > record.dFecha_hora_inicio:
                            return {
                                'warning': {
                                    'title': 'Posible solapamiento de sala',
                                    'message': 'La sala ya está ocupada por una entrevista en ese intervalo de tiempo.',
                                }
                            }
    def action_print_sesion(self):
        self.ensure_one()
        report = self.env.ref('RRHH_UPO.action_rrhh_upo_sesion_report', raise_if_not_found=False)
        if not report:
            report = self.env['ir.actions.report'].search(
                [('report_name', '=', 'RRHH_UPO.report_sesion_template')], limit=1
            )
        if not report:
            raise UserError(
                "No se encontró la acción de informe 'RRHH_UPO.action_rrhh_upo_sesion_report' "
                "ni un reporte con report_name='RRHH_UPO.report_sesion_template'."
            )
        return report.report_action(self)
    