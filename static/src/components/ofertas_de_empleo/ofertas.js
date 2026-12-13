/** @odoo-module **/

import { registry } from '@web/core/registry';
import { Component, useState, onWillStart, useRef } from '@odoo/owl';
import { useService } from "@web/core/utils/hooks";

class OfertasEmpleoComponent extends Component {

    setup() {
        this.state = useState({
            oferta: {
                name: "",
                sNombrePuesto: "",
                sDescripcion: "",
                dFechaPublicacion: "",
                dFechaLimite: "",
                iVacantes: 1,
                bPublicada: false
            },
            ofertaList: [],
            isEdit: false,
            activeId: false,
        });

        this.orm = useService("orm");
        this.model = "rrhh_upo.oferta_empleo";
        this.searchInput = useRef("search-input");

        onWillStart(async () => {
            await this.getAllOfertas();
        });
    }

    async getAllOfertas() {
        this.state.ofertaList = await this.orm.searchRead(
            this.model,
            [],
            [
                "name",
                "sNombrePuesto",
                "sDescripcion",
                "dFechaPublicacion",
                "dFechaLimite",
                "iVacantes",
                "bPublicada"
            ]
        );
    }

    formatDateForInput(date) {
        if (!date) return "";
        return date.replace(" ", "T").slice(0, 16);
    }

    formatDateForOdoo(date) {
        if (!date) return false;
        return date.replace("T", " ") + ":00";
    }

    addOferta() {
        this.resetForm();
        this.state.activeId = false;
        this.state.isEdit = false;
    }

    editOferta(oferta) {
        this.state.activeId = oferta.id;
        this.state.isEdit = true;

        this.state.oferta = {
            name: oferta.name,
            sNombrePuesto: oferta.sNombrePuesto,
            sDescripcion: oferta.sDescripcion || "",
            dFechaPublicacion: this.formatDateForInput(
                oferta.dFechaPublicacion
            ),
            dFechaLimite: this.formatDateForInput(
                oferta.dFechaLimite
            ),
            iVacantes: oferta.iVacantes,
            bPublicada: oferta.bPublicada
        };
    }

    async saveOferta() {
        const oferta = this.state.oferta;

        if (!oferta.name.trim() ||
            !oferta.sNombrePuesto.trim() ||
            !oferta.dFechaPublicacion ||
            !oferta.dFechaLimite ||
            !oferta.iVacantes) {
            alert("Debes rellenar todos los campos obligatorios");
            return;
        }

        const vacantes = parseInt(oferta.iVacantes);

        if (isNaN(vacantes) || vacantes <= 0) {
            alert("El número de vacantes debe ser mayor que cero");
            return;
        }

        if (new Date(oferta.dFechaLimite) <=
            new Date(oferta.dFechaPublicacion)) {
            alert("La fecha límite debe ser posterior a la fecha de publicación");
            return;
        }

        const valores = {
            name: oferta.name.trim(),
            sNombrePuesto: oferta.sNombrePuesto.trim(),
            sDescripcion: oferta.sDescripcion,
            dFechaPublicacion: this.formatDateForOdoo(
                oferta.dFechaPublicacion
            ),
            dFechaLimite: this.formatDateForOdoo(
                oferta.dFechaLimite
            ),
            iVacantes: vacantes,
            bPublicada: oferta.bPublicada
        };

        if (!this.state.isEdit) {
            await this.orm.create(this.model, [valores]);
        } else {
            await this.orm.write(
                this.model,
                [this.state.activeId],
                valores
            );
        }

        const closeBtn = document.querySelector(
            '#ofertaModal [data-bs-dismiss="modal"]'
        );

        if (closeBtn) closeBtn.click();

        this.resetForm();
        await this.getAllOfertas();

        alert("Oferta guardada correctamente");
    }

    resetForm() {
        this.state.oferta = {
            name: "",
            sNombrePuesto: "",
            sDescripcion: "",
            dFechaPublicacion: "",
            dFechaLimite: "",
            iVacantes: 1,
            bPublicada: false
        };

        this.state.activeId = false;
        this.state.isEdit = false;
    }

    async deleteOferta(oferta) {
        if (!confirm("¿Estás seguro de que quieres eliminar esta oferta?")) {
            return;
        }

        await this.orm.unlink(this.model, [oferta.id]);
        await this.getAllOfertas();
    }

    async searchOfertas() {
        const text = this.searchInput.el.value;

        this.state.ofertaList = await this.orm.searchRead(
            this.model,
            [
                '|',
                ['name', 'ilike', text],
                ['sNombrePuesto', 'ilike', text]
            ],
            [
                "name",
                "sNombrePuesto",
                "sDescripcion",
                "dFechaPublicacion",
                "dFechaLimite",
                "iVacantes",
                "bPublicada"
            ]
        );
    }
}

OfertasEmpleoComponent.template = 'rrhh_upo.OfertasEmpleoComponent';

registry.category('actions').add(
    'rrhh_upo.action_OfertasEmpleoComponent',
    OfertasEmpleoComponent
);
