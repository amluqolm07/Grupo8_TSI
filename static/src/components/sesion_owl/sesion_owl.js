/** @odoo-module **/
import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class SesionOwl extends Component {
    static template = "RRHH_UPO.SesionOwl";

    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.state = useState({ sesiones: [] });

        onWillStart(async () => {
            await this.cargarSesiones();
        });
    }

    async cargarSesiones() {
        this.state.sesiones = await this.orm.searchRead(
            "rrhh_upo.sesion",
            [],
            ["name", "dFecha_hora_inicio", "iAsistentes_previstos", "iAsistentes_reales", "bGrabada", "sIncidencias", "sEstado", "sala_id"]
        );
    }

    async modificarAsistentes(sesion, delta) {
        const nuevoValor = Math.max(0, (sesion.iAsistentes_reales || 0) + delta);
        await this.orm.write("rrhh_upo.sesion", [sesion.id], { iAsistentes_reales: nuevoValor });
        sesion.iAsistentes_reales = nuevoValor;
    }

    async toggleGrabada(sesion) {
        const nuevoEstado = !sesion.bGrabada;
        await this.orm.write("rrhh_upo.sesion", [sesion.id], { bGrabada: nuevoEstado });
        sesion.bGrabada = nuevoEstado;
        this.notification.add("Estado de grabación actualizado", { type: "info" });
    }

    async guardarIncidencia(sesion, ev) {
        await this.orm.write("rrhh_upo.sesion", [sesion.id], { sIncidencias: ev.target.value || false });
        sesion.sIncidencias = ev.target.value;
        this.notification.add("Incidencia guardada", { type: "success" });
    }
}

registry.category("actions").add("rrhh_upo.sesion_owl_action", SesionOwl);