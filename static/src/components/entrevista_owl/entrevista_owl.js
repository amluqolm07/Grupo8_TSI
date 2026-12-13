/** @odoo-module **/
import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class EntrevistaOwl extends Component {
    static template = "RRHH_UPO.EntrevistaOwl";

    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.state = useState({ entrevistas: [] });

        onWillStart(async () => {
            this.state.entrevistas = await this.orm.searchRead(
                "rrhh_upo.entrevista",
                [],
                ["name", "dFecha_hora_inicio", "sApuntes", "sResultado"]
            );
        });
    }

    async guardarEvaluacion(entrevista) {
        await this.orm.write("rrhh_upo.entrevista", [entrevista.id], {
            sApuntes: entrevista.sApuntes || false,
            sResultado: entrevista.sResultado || false,
        });
        this.notification.add(`Evaluación guardada para ${entrevista.name}`, { type: "success" });
    }
}

registry.category("actions").add("rrhh_upo.entrevista_owl_action", EntrevistaOwl);