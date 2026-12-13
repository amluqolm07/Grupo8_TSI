/** @odoo-module **/

import { registry } from '@web/core/registry';
import { Component, useState, onWillStart, useRef } from '@odoo/owl';
import { useService } from "@web/core/utils/hooks";

class ContratosComponent extends Component {

    setup() {
        this.state = useState({
            contrato: {
                name: "",
                dFechaInicio: "",
                dFechaFin: "",
                bActivo: true,
                fSalarioBase: 0,
                tipo_contrato_id: false
            },
            contratoList: [],
            tipoContratoList: [],
            isEdit: false,
            activeId: false,
        });

        this.orm = useService("orm");
        this.model = "rrhh_upo.contrato";
        this.searchInput = useRef("search-input");

        onWillStart(async () => {
            await this.getAllContratos();
            await this.getTiposContrato();
        });
    }

    
    async getAllContratos() {
        this.state.contratoList = await this.orm.searchRead(
            this.model,
            [],
            ["name", "dFechaInicio", "dFechaFin", "bActivo",
             "fSalarioBase", "tipo_contrato_id"]
        );
    }

    
    async getTiposContrato() {
        this.state.tipoContratoList = await this.orm.searchRead(
            "rrhh_upo.tipo_contrato",
            [],
            ["sNombre", "name"]
        );
    }

    
    formatDateForInput(date) {
        if (!date) {
            return "";
        }

        return date.replace(" ", "T").slice(0, 16);
    }

    
    formatDateForOdoo(date) {
        if (!date) {
            return false;
        }

        return date.replace("T", " ") + ":00";
    }

    
    addContrato() {
        this.resetForm();
        this.state.activeId = false;
        this.state.isEdit = false;
    }

    
    editContrato(contrato) {
        this.state.activeId = contrato.id;
        this.state.isEdit = true;

        this.state.contrato = {
            name: contrato.name,
            dFechaInicio: this.formatDateForInput(contrato.dFechaInicio),
            dFechaFin: this.formatDateForInput(contrato.dFechaFin),
            bActivo: contrato.bActivo,
            fSalarioBase: contrato.fSalarioBase,
            tipo_contrato_id: contrato.tipo_contrato_id
                ? contrato.tipo_contrato_id[0]
                : false
        };
    }

    
    async saveContrato() {
        const contrato = this.state.contrato;

        // Comprobar los campos obligatorios
        if (!contrato.name.trim() ||
            !contrato.dFechaInicio ||
            !contrato.fSalarioBase ||
            !contrato.tipo_contrato_id) {

            alert("Debes rellenar todos los campos obligatorios");
            return;
        }

        
        const salario = parseFloat(contrato.fSalarioBase);

        if (isNaN(salario) || salario <= 0) {
            alert("El salario base debe ser mayor que cero");
            return;
        }

        
        const tipoId = parseInt(contrato.tipo_contrato_id);

        const tipoSeleccionado = this.state.tipoContratoList.find(
            tipo => tipo.id === tipoId
        );

        if (!tipoSeleccionado) {
            alert("Debes seleccionar un tipo de contrato válido");
            return;
        }

        
        if (tipoSeleccionado.name === "indefinido" && contrato.dFechaFin) {
            alert("Un contrato indefinido no puede tener fecha de fin");
            return;
        }

        if (tipoSeleccionado.name !== "indefinido" && !contrato.dFechaFin) {
            alert("Este tipo de contrato necesita una fecha de fin");
            return;
        }

        if (contrato.dFechaFin &&
            contrato.dFechaFin <= contrato.dFechaInicio) {

            alert("La fecha de fin debe ser posterior a la de inicio");
            return;
        }

        
        const valores = {
            name: contrato.name.trim(),
            dFechaInicio: this.formatDateForOdoo(contrato.dFechaInicio),
            dFechaFin: this.formatDateForOdoo(contrato.dFechaFin),
            bActivo: contrato.bActivo,
            fSalarioBase: salario,
            tipo_contrato_id: tipoId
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
            '#contratoModal [data-bs-dismiss="modal"]'
        );

        if (closeBtn) {
            closeBtn.click();
        }

        
        this.resetForm();
        await this.getAllContratos();

        alert("Contrato guardado correctamente");
    }

    
    resetForm() {
        this.state.contrato = {
            name: "",
            dFechaInicio: "",
            dFechaFin: "",
            bActivo: true,
            fSalarioBase: 0,
            tipo_contrato_id: false
        };

        this.state.activeId = false;
        this.state.isEdit = false;
    }

   
    async deleteContrato(contrato) {
        if (!confirm("¿Estás seguro de que quieres eliminar este contrato?")) {
            return;
        }

        await this.orm.unlink(this.model, [contrato.id]);
        await this.getAllContratos();
    }

    
    async searchContratos() {
        const text = this.searchInput.el.value;

        this.state.contratoList = await this.orm.searchRead(
            this.model,
            [['name', 'ilike', text]],
            ["name", "dFechaInicio", "dFechaFin", "bActivo",
             "fSalarioBase", "tipo_contrato_id"]
        );
    }
}

ContratosComponent.template = 'rrhh_upo.ContratosComponent';

registry.category('actions').add(
    'rrhh_upo.action_ContratosComponent',
    ContratosComponent
);
