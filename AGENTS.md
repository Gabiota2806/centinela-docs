# Contexto y Directivas del Proyecto TIF (Antigravity Workspace Rule)

## 📌 Contexto Institucional y Académico
- **Institución:** Universidad Tecnológica Nacional – Facultad Regional Resistencia (UTN FRRe).
- **Sede:** Extensión Áulica Formosa Capital, Instituto Politécnico Formosa (IPP).
- **Carrera:** Tecnicatura Universitaria en Programación (TUP) – 2º Año, 2º Cuatrimestre (Último cuatrimestre).
- **Asignatura:** Trabajo Final Integrador (TIF / TFI). Materia obligatoria con defensa final presencial.
- **Equipo Docente:** Mg. Federico Horacio Britez y Lic. Eduardo Roig.
- **Equipo de Alumnos:**
  - **Antonio Gabriel Pineda** (Usuario principal): Desarrollador Full Stack, Analítica Geoespacial & QA. (Entorno: Google Antigravity).
  - **Valeria Budiño**: Desarrolladora Frontend & UX/UI. (Entorno preferido: Claude Code).
  - **Enrique Maximiliano González**: Desarrollador Backend & Arquitectura de Datos. (Entorno preferido: Google Antigravity / OpenCode).
- **Proyecto:** *“Sistema de Gestión de Triage Digital y Alerta Temprana Epidemiológica para Centros de Atención Primaria de la Salud (CAPS)”*.

---

## ⚙️ Directivas Obligatorias para el Asistente Antigravity en Cualquier Dispositivo (PC Escritorio o Notebook)

1. **Memoria Viva y Sincronización:**
   - En cualquier nueva conversación o sesión iniciada en este workspace, debes consultar de inmediato el archivo `ESTADO_DEL_PROYECTO.md` para conocer las últimas decisiones tomadas, el avance de los sprints y los próximos pasos.
   - Antes de cerrar un hito o sesión de trabajo, asiste al usuario actualizando `ESTADO_DEL_PROYECTO.md` con las nuevas decisiones o cambios acordados.

2. **Alineación con la Cátedra:**
   - Cumplir estrictamente con la estructura de `Plan de Trabajo/plantillaDePlanDeTrabajo.md`.
   - Considerar el cómputo formal de **95 horas de dedicación por alumno (Total: 285 hs)** distribuidas en etapas/sprints.
   - Planificar la gestión bajo metodologías ágiles (tableros Kanban en Jira individual y general, repositorio GitHub con control de versiones y ramas).
   - Incluir consideraciones éticas: Ley N° 25.326 de Protección de Datos Personales (anonimización médica en capas analíticas) y prácticas de Green Software (software sustentable y eficiente).

3. **Arquitectura y Enfoque Técnico Acordado:**
   - **Core Operativo:** Laravel (PHP) con Blade, Breeze, Livewire, Alpine.js y TailwindCSS para gestión de pacientes y colas de triage.
   - **Motor Epidemiológico:** Python (FastAPI / Pandas) para correlación de consultas febriles con datos meteorológicos (Open-Meteo API).
   - **Protocolo Clínico:** Sistema Manchester de Triage (MTS) de 5 niveles por colores.
   - **Geoespacial:** Leaflet.js con OpenStreetMap y capas GeoJSON de barrios de Formosa Capital.
