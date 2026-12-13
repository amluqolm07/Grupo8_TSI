/** @odoo-module **/

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

class FormularioTituloIdioma extends Component {
    setup() {
        this.orm = useService("orm");
        this.state = useState({
            registro: {
                idioma: "",
                academia: "",
                nivel_id: "",
            },
            niveles: [], 
        });

        onWillStart(async () => {
            this.state.niveles = await this.orm.searchRead(
                "rrhh_upo.nivel",
                [],
                ["id", "nivel"]
            );
        });
    }

    async guardar() {
        if (!this.state.registro.idioma || !this.state.registro.academia || !this.state.registro.nivel_id) {
            return;
        }

        await this.orm.create("rrhh_upo.titulo_idioma", [{
            idioma: this.state.registro.idioma,
            academia: this.state.registro.academia,
            nivel_id: this.state.registro.nivel_id,
        }]);

        this.state.registro.idioma = "";
        this.state.registro.academia = "";
        this.state.registro.nivel_id = "";
    }
}

FormularioTituloIdioma.template = "rrhh_upo.FormularioTituloIdiomaTemplate";
registry.category("actions").add("rrhh_upo.action_form_titulo_idioma_js", FormularioTituloIdioma);

