/** @odoo-module **/
import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class CitaOwl extends Component {
    static template = "RRHH_UPO.CitaOwl";

    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.state = useState({
            citas: [],
            filtroEstado: "pendiente",
            conclusiones: {},
        });

        onWillStart(async () => {
            await this.cargarCitas();
        });
    }

    async cargarCitas() {
        const domain = this.state.filtroEstado ? [["sEstado", "=", this.state.filtroEstado]] : [];
        const citas = await this.orm.searchRead(
            "rrhh_upo.cita",
            domain,
            ["name", "sMotivo", "dFecha_hora_cita", "fDuracion", "sEstado", "sConclusion", "sala_id"]
        );
        const conclusiones = {};
        for (const c of citas) {
            conclusiones[c.id] = c.sConclusion || "";
        }
        this.state.conclusiones = conclusiones;
        this.state.citas = citas;
    }

    async cambiarFiltro(ev) {
        this.state.filtroEstado = ev.target.value;
        await this.cargarCitas();
    }

    async actualizarCita(citaId, nuevoEstado) {
        await this.orm.write("rrhh_upo.cita", [citaId], {
            sEstado: nuevoEstado,
            sConclusion: this.state.conclusiones[citaId] || "",
        });
        this.notification.add(`Cita actualizada a ${nuevoEstado}`, { type: "success" });
        await this.cargarCitas();
    }
}

registry.category("actions").add("rrhh_upo.cita_owl_action", CitaOwl);