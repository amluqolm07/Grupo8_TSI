/** @odoo-module **/

import { registry } from '@web/core/registry';
import { Component, useState, onWillStart, useRef } from '@odoo/owl';
import { useService } from "@web/core/utils/hooks";

class NominasComponent extends Component {

    setup() {
        this.state = useState({
            nomina: {
                sPeriodoMes: "",
                iPeriodoAnio: new Date().getFullYear(),
                fSalarioBruto: 0,
                dFechaEmision: "",
                bEmitida: false,
                contrato_id: false
            },
            nominaList: [],
            contratoList: [],
            isEdit: false,
            activeId: false,
        });

        this.orm = useService("orm");
        this.model = "rrhh_upo.nomina";
        this.searchInput = useRef("search-input");

        onWillStart(async () => {
            await this.getAllNominas();
            await this.getContratos();
        });
    }

    async getAllNominas() {
        this.state.nominaList = await this.orm.searchRead(
            this.model,
            [],
            [
                "name",
                "sPeriodoMes",
                "iPeriodoAnio",
                "fSalarioBruto",
                "dFechaEmision",
                "fTotalDeducciones",
                "fSalarioNeto",
                "bEmitida",
                "contrato_id"
            ]
        );
    }

    async getContratos() {
        this.state.contratoList = await this.orm.searchRead(
            "rrhh_upo.contrato",
            [],
            ["name"]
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

    addNomina() {
        this.resetForm();
        this.state.activeId = false;
        this.state.isEdit = false;
    }

    editNomina(nomina) {
        this.state.activeId = nomina.id;
        this.state.isEdit = true;

        this.state.nomina = {
            sPeriodoMes: nomina.sPeriodoMes,
            iPeriodoAnio: nomina.iPeriodoAnio,
            fSalarioBruto: nomina.fSalarioBruto,
            dFechaEmision: this.formatDateForInput(nomina.dFechaEmision),
            bEmitida: nomina.bEmitida,
            contrato_id: nomina.contrato_id
                ? nomina.contrato_id[0]
                : false
        };
    }

    async saveNomina() {
        const nomina = this.state.nomina;

        if (!nomina.sPeriodoMes ||
            !nomina.iPeriodoAnio ||
            !nomina.fSalarioBruto ||
            !nomina.dFechaEmision ||
            !nomina.contrato_id) {
            alert("Debes rellenar todos los campos obligatorios");
            return;
        }

        const anio = parseInt(nomina.iPeriodoAnio);
        if (isNaN(anio) ||
            anio < 1997 ||
            anio > new Date().getFullYear()) {
            alert("El año debe estar entre 1997 y el año actual");
            return;
        }

        const salario = parseFloat(nomina.fSalarioBruto);
        if (isNaN(salario) || salario <= 0) {
            alert("El salario bruto debe ser mayor que cero");
            return;
        }

        if (new Date(nomina.dFechaEmision) > new Date()) {
            alert("La fecha de emisión no puede ser futura");
            return;
        }

        if (!this.state.isEdit && nomina.bEmitida) {
            alert("Primero crea la nómina como borrador, añade al menos un concepto desde el menú Conceptos y después podrás emitirla.");
            return;
        }

        const valores = {
            sPeriodoMes: nomina.sPeriodoMes,
            iPeriodoAnio: anio,
            fSalarioBruto: salario,
            dFechaEmision: this.formatDateForOdoo(nomina.dFechaEmision),
            bEmitida: nomina.bEmitida,
            contrato_id: parseInt(nomina.contrato_id)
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
            '#nominaModal [data-bs-dismiss="modal"]'
        );
        if (closeBtn) closeBtn.click();

        this.resetForm();
        await this.getAllNominas();

        alert("Nómina guardada correctamente");
    }

    resetForm() {
        this.state.nomina = {
            sPeriodoMes: "",
            iPeriodoAnio: new Date().getFullYear(),
            fSalarioBruto: 0,
            dFechaEmision: "",
            bEmitida: false,
            contrato_id: false
        };

        this.state.activeId = false;
        this.state.isEdit = false;
    }

    async deleteNomina(nomina) {
        if (!confirm("¿Estás seguro de que quieres eliminar esta nómina?")) {
            return;
        }

        await this.orm.unlink(this.model,  [nomina.id]);
        await this.getAllNominas();
    }

    async searchNominas() {
        const text = this.searchInput.el.value;

        this.state.nominaList = await this.orm.searchRead(
            this.model,
            [['name', 'ilike', text]],
            [
                "name",
                "sPeriodoMes",
                "iPeriodoAnio",
                "fSalarioBruto",
                "dFechaEmision",
                "fTotalDeducciones",
                "fSalarioNeto",
                "bEmitida",
                "contrato_id"
            ]
        );
    }
}

NominasComponent.template = 'rrhh_upo.NominasComponent';

registry.category('actions').add(
    'rrhh_upo.action_NominasComponent',
    NominasComponent
);
