# 📊 Estado Vivo del Proyecto (Memory Ledger)
> Este archivo mantiene la sincronización de contexto y decisiones entre la **PC de Escritorio** y la **Notebook**. Se actualiza al final de cada sesión de trabajo.

---

## 📅 Última Actualización (Sesión 13 - Cierre Sprint 3 y Planificación Bugfix Sprint 4)
- **Fecha y Hora:** 18 de Noviembre de 2026 – 18:55
- **Dispositivo emisor:** PC Escritorio (Gabriel Pineda)
- **Hito alcanzado:** 
  1. **Cierre Formal de Sprint 3 (`CEN-18` / Sprint `220`):** Mergeados en `develop` hasta PR #15 (`CEN-34` a `CEN-41`: Admisión, árbol MTS, 105 barrios PostGIS, Ticket 80 mm, Clinical Override modal + auditoría inmutable y scopes de cola), con **262 tests PHPUnit en verde**.
  2. **Revisión de Flujo y Planificación Bugfix Sprint 4 (`CEN-72` / `CEN-73`–`CEN-78`, 21 SP):**
     - Unificación de Admisión + Signos Vitales + Motivo de Consulta (arriba de discriminadores MTS) en `/pacientes/nuevo` con búsqueda/precarga editable por DNI, bloqueo ante triage activo (`pending_consultation`, `called`, `in_consultation`) y posición estimada `#N` en confirmación y ticket 80 mm.
     - Habilitación de `triage_nurse` en `access-admission` (convalidado por encuesta CAPS Codda), `PrintTicket` habilitado en admisión y Padrón `/pacientes` (`PatientDirectory`).
     - Evolución de `/triage` con buscador por DNI, pestaña *"En espera"* (edición con recálculo y auditoría en `triage_audit_logs`) y pestaña *"Historial"*, más remediación UI (`pr-*`, `pointer-events-none`, `wire:target="save"`).
  3. **Adaptación de Cola Médica y Consultorio (`CEN-42`–`CEN-47`, 36 SP):** Incorporación de `TriageStatus::CALLED`, acciones selectivas sobre `called` (*Ingresar a consulta*, *Volver a espera*, *Cancelar/Ausente*), visualización de `#N`/`TR-XXXXX` y signos vitales en `ConsultationRoom`, y actualización del test E2E `CEN-46`.
  4. **Sincronización Multiherramienta:** Jira Cloud, `centinela/docs/backlog.md`, `docs/specs/{auth,pacientes,triage,global_spec}.md`, Notion y Obsidian (`Memoria`) actualizados.

---

## 🎯 Situación Actual del Proyecto
1. **Fase:** Plan de Trabajo formal cerrado e integrado al 100%, listo para revisión final y presentación a la cátedra.
2. **Aval Docente Confirmado:**
   - Cátedra TFI (Britez & Roig) aprobó la modalidad de *Propuesta de Innovación Tecnológica e Inventiva Propia* para la red de CAPS de Formosa Capital.
3. **Documentos Clave Disponibles:**
   - **`Plan de Trabajo/Plan_de_Trabajo_TIF.md`**: Documento formal completo con antecedentes, arquitectura distribuida Edge-to-Hub (Mermaid), matriz de 4 roles RBAC, resiliencia offline, requerimientos RF01 a RF12, RNF01 a RNF06, matriz de 8 Sprints (285 hs), Backlog de Jira, PERT/Gantt y articulación curricular.
   - **`Plan de Trabajo/Analisis_Entrevista_CAPS_Codda.md`**: Documento formal de relevamiento empírico y validación de requerimientos con el personal de salud del CAPS Dr. Luis María Codda (Barrio Bernardino Rivadavia / Lote 4).
   - **`Plan de Trabajo/Justificacion_Arquitectonica_Roles_Enum_SOLID.md`**: Justificación formal ante tribunal docente sobre la adopción de Enums nativos PHP 8.3 y desacoplamiento con Gates/Policies bajo principios SOLID y DDD.
   - **`Cuestionario_Roles_y_Arquitectura_Multitenant.md`**: Documento de debate grupal completado con los acuerdos técnicos de los 5 ejes.
   - **`Plan de Trabajo/Entrevista_Personal_Salud_CAPS.md`**: Instrumento formal de relevamiento de campo para el personal de salud de los CAPS de Formosa.
   - **`Plan de Trabajo/Formulario_Google_Relevamiento_CAPS.md`**: Plantilla unificada lista para copiar y pegar en Google Forms.
   - **Repositorio de Documentación:** [`Gabiota2806/centinela-docs`](https://github.com/Gabiota2806/centinela-docs) (Privado, con tags `v1.0.0` y `v1.1.0`).
   - **Repositorio de Código del Sistema:** [`Gabiota2806/centinela`](https://github.com/Gabiota2806/centinela) (Privado, ramas `main` y `develop`).

---

## 🔜 Próximos Pasos Inmediatos (Sprint 4 Activo · `CEN-19`)
1. **Bloque Bugfix de Entrada (`CEN-72` — 21 SP):**
   - **Enrique González:** [`CEN-73`](https://gabrielp2806.atlassian.net/browse/CEN-73) (`triage_nurse` en `access-admission`, `PrintTicket` en admisión y Padrón `/pacientes`).
   - **Gabriel Pineda:** [`CEN-74`](https://gabrielp2806.atlassian.net/browse/CEN-74) (`/pacientes/nuevo` unificado), [`CEN-75`](https://gabrielp2806.atlassian.net/browse/CEN-75) (posición `#N` en cola/ticket), [`CEN-76`](https://gabrielp2806.atlassian.net/browse/CEN-76) (espera/edición/historial/DNI en `/triage`) y [`CEN-78`](https://gabrielp2806.atlassian.net/browse/CEN-78) (suite Feature/Livewire).
   - **Valeria Budiño:** [`CEN-77`](https://gabrielp2806.atlassian.net/browse/CEN-77) (remediación UI/UX de signos vitales, `wire:target="save"` y tokens `ui/spec.md`).
2. **Cola Médica y Consultorio (`CEN-42`–`CEN-47`, 36 SP):**
   - Implementar `MedicalQueue` (`CEN-42`, `CEN-43`) con retorno selectivo de `called` (`CEN-44`), índice compuesto (`CEN-45`), `ConsultationRoom` (`CEN-47`) y pruebas E2E (`CEN-46`).

---

## 💡 Acuerdos y Decisiones Técnicas Consolidadas
- **Arquitectura Global:** **Distribuida "Edge-to-Hub"**. Nodos periféricos on-premise en cada CAPS comunicados vía HTTPS REST API con un Hub Central ministerial.
- **Core Web Local (Edge):** **Laravel 13.x (PHP 8.3+)** con Livewire 3, Alpine.js, TailwindCSS y colas de sincronización asíncrona (*Laravel Queues / Outbox Pattern*) con reintentos automáticos (*Offline-First*).
- **Base de Datos Local & Central:** **PostgreSQL 16** local en cada CAPS para transaccionalidad clínica (datos identificatorios nunca salen a la WAN). **PostgreSQL 16 + PostGIS** central para ingesta analítica y cruce espacial con barrios de Formosa.
- **Seguridad e Ingesta:** Endpoint central `POST /api/v1/telemetry` en **FastAPI (Python 3.12)** con validación Pydantic y autenticación de nodos mediante API Key fija en cabecera (`X-CAPS-Key`).
- **Motor Analítico & Machine Learning:** **Python 3.12+ (FastAPI)** con **Scikit-Learn** (Random Forest / Detección de Anomalías) y **Pandas**.
- **Visualización Geoespacial Híbrida:** **Leaflet.js + OpenStreetMap + Capas GeoJSON** de barrios de Formosa Capital con mapas de calor y coropletas. Tablero ministerial completo y visor en modo lectura para personal de CAPS cuando hay red.
- **APIs Meteorológicas:** **Open-Meteo API** (datos meteorológicos de Formosa: -26.18, -58.17).
- **Protocolo Clínico de Triage:** **Sistema Manchester de Triage (MTS)** de 5 niveles por colores, como CDSS con **Clinical Override** (reclasificación manual justificada y auditoría inmutable en `triage_audit_logs`).
- **Aspectos Éticos y Sustentabilidad:** Privacidad por diseño (*Privacy by Design*) según Ley N° 25.326 y prácticas de Green Software.
- **Gestión Ágil:** 8 Sprints semanales (máximo 1 semana por Sprint) computando **95 horas por alumno (285 hs globales)**; tableros Kanban en Jira y repositorio GitHub bajo GitFlow.

---

## 📝 Bitácora de Sesiones

### Sesión 1 (11/09/2026 - PC Escritorio):
- Análisis completo de los 3 documentos iniciales de la cátedra.
- Definición del stack híbrido inicial y protocolo Manchester.
- Creación de `Cuestionario_Decisiones_Equipo.md`.
- Configuración del sistema de sincronización multiescritorio (`AGENTS.md`, `ESTADO_DEL_PROYECTO.md`, `FLUJO_DE_TRABAJO_DISPOSITIVOS.md`).
- Creación de `Plan de Trabajo/Guia_Conceptos_Clave_Plan_de_Trabajo.md`.

### Sesión 2 (18/09/2026 - PC Escritorio tras reunión grupal y consulta docente):
- Integración de las respuestas completas de `Cuestionario_Decisiones_Equipo.md`.
- Incorporación de la aprobación docente para la modalidad de *Inventiva Propia*.
- Selección definitiva de **PostgreSQL + PostGIS** y **Machine Learning con Scikit-learn**.
- Actualización de stack a **Laravel 13.x**.
- Adopción de regla estricta de Sprints semanales (máximo 1 semana por sprint).
- Integración del **Plan de Estudio 2024 de la TUP** (materias cursadas y planificaciones de Programación 3 y 4).
- Redacción y generación del documento formal completo: **`Plan de Trabajo/Plan_de_Trabajo_TIF.md`**.
- Incorporación del requerimiento de **Clinical Override y auditoría clínica inmutable** (RF11 y HU09) respetando la modificación manual de barrios del usuario.

### Sesión 3 (22/09/2026 - PC Escritorio):
- Análisis arquitectónico de roles y alcance institucional (multi-inquilino vs. monocentro).
- Creación de [`Cuestionario_Roles_y_Arquitectura_Multitenant.md`](file:///mnt/Datos/Datos/Documentos/TUP/Cuarto%20Cuatrimestre/TIF/Proyecto/Cuestionario_Roles_y_Arquitectura_Multitenant.md) estructurado en 5 ejes de discusión técnica para debate con Valeria y Maximiliano.
- Planificación para la actualización quirúrgica de RF01, RNF01, HU01 y arquitectura Mermaid en `Plan_de_Trabajo_TIF.md` tras el consenso del equipo.

### Sesión 4 (22/09/2026 - PC Escritorio):
- Entrevista de diseño técnico (`/grill-me`) sobre modelo de despliegue, offline-first y Ley 25.326.
- Definición de la **Arquitectura Distribuida Edge-to-Hub**: servidores locales físicos en cada CAPS (Laravel 13 + PostgreSQL 16) con cola asíncrona (Outbox Pattern) y envío de telemetría anonimizada a FastAPI central vía API Key (`X-CAPS-Key`).
- Aprobación del esquema de 4 roles (Admisión, Triage MTS, Médico y Autoridad Ministerial) con panel híbrido de visualización epidemiológica.
- Actualización de [`Cuestionario_Roles_y_Arquitectura_Multitenant.md`](file:///mnt/Datos/Datos/Documentos/TUP/Cuarto%20Cuatrimestre/TIF/Proyecto/Cuestionario_Roles_y_Arquitectura_Multitenant.md) con las opciones y notas de acuerdo unánimes.
- Actualización integral de [`Plan de Trabajo/Plan_de_Trabajo_TIF.md`](file:///mnt/Datos/Datos/Documentos/TUP/Cuarto%20Cuatrimestre/TIF/Proyecto/Plan%20de%20Trabajo/Plan_de_Trabajo_TIF.md) (RF01, RF12, RNF01, RNF06, diagrama Mermaid Edge-to-Hub, HU01 y HU06).

### Sesión 5 (19/10/2026 - Notebook):
- Diseño y generación del cuestionario híbrido para el personal de salud de CAPS (`Plan de Trabajo/Entrevista_Personal_Salud_CAPS.md`).
- Integración de preguntas clave sobre: dotación y roles por turno, envejecimiento de cola médica (pacientes verdes/azules que esperan de más), desacuerdos clínicos médico-enfermero (*Clinical Override*), derivaciones de emergencia (SIPEC), y propuestas de mejora adaptadas a restricciones burocráticas reales.
- Inclusión de guía para Google Forms con recomendación de preguntas obligatorias vs. opcionales y preservación del anonimato.
- Handoff para revisión y contraste conjunto con el agente de Valeria Budiño.

### Sesión 6 (27/10/2026 - PC Escritorio):
- **Verificación y Configuración de Jira:** Operación exitosa de credenciales vía Jira MCP Server en el proyecto `Centinela` (`CEN`, Tablero 102). Creación de Épicas `CEN-1` (Sprint 1) y `CEN-2` (Sprint 2).
- Carga de HU00 (`CEN-3`) y 6 subtareas (T1.1 a T1.6, `CEN-4` a `CEN-9`) asociadas al Sprint 1 (186), transicionadas a "Listo" (*Done*) y cierre formal del Sprint 1.
- Creación y activación de Sprint 2 (`187`, "Sprint 2: Repositorio y BD") con Historia HU01 (`CEN-10`) y subtareas T2.1 a T2.6 (`CEN-11` a `CEN-16`), dejando T2.1 en "En curso" (*In Progress*).
- **Limpieza de Jira y Asignación de Miembros:** Actualización de títulos eliminando nombres y horas del texto, asignando formalmente a cada integrante vía `accountId` (Valeria, Enrique, Gabriel) e imputando la estimación en el campo nativo de Story Points.
- **Extracción y Análisis de Relevamiento de Campo:** Integración con Google Sheets para procesar la entrevista al CAPS Dr. Luis María Codda (Barrio Bernardino Rivadavia / Lote 4).
- Generación de [`Plan de Trabajo/Analisis_Entrevista_CAPS_Codda.md`](file:///home/gabrielp2806/Documentos/TUP/Cuarto%20Cuatrimestre/TIF/Proyecto/Plan%20de%20Trabajo/Analisis_Entrevista_CAPS_Codda.md), convalidando empíricamente los 8 requerimientos principales (SIGHO 4.0, Ficha SFI, Clinical Override y Offline-First).
- **Versionado de Documentación:** Creación del repositorio Git local en `Proyecto/`, publicación del repositorio privado [`Gabiota2806/centinela-docs`](https://github.com/Gabiota2806/centinela-docs) en GitHub con tags semánticos: `v1.0.0` y `v1.1.0`.
- **Justificación Arquitectónica SOLID:** Redacción y versionado de [`Plan de Trabajo/Justificacion_Arquitectonica_Roles_Enum_SOLID.md`](file:///home/gabrielp2806/Documentos/TUP/Cuarto%20Cuatrimestre/TIF/Proyecto/Plan%20de%20Trabajo/Justificacion_Arquitectonica_Roles_Enum_SOLID.md) fundamentando la adopción de Enums para tipos de dominio cerrados desacoplados con Gates/Policies de Laravel.
- **Inicialización del Repositorio de Código (`Centinela`):** Creación del directorio hermano `../Centinela`, boilerplate limpio de Laravel 13 con Livewire 3, Breeze, TailwindCSS y `docker-compose.yml` para PostgreSQL 16 + PostGIS. Publicación del repositorio privado [`Gabiota2806/centinela`](https://github.com/Gabiota2806/centinela) bajo GitFlow (`main` y `develop`).

### Sesión 7 (04/11/2026 - PC Escritorio):
- Auditoría y sincronización completa de Jira con el código real en `Centinela` (`develop`).
- Transición a "Listo" de `CEN-1` (Sprint 1) y `CEN-11` (GitFlow/Jira).
- Transición a "En curso" de `CEN-2`, `CEN-10`, `CEN-12` (Tailwind/Layouts) y `CEN-13` (PostgreSQL/PostGIS).
- Publicación y estructuración en Notion de las directivas operativas para las 3 semanas finales:
  - **Valeria Budiño:** Autonomía visual en branding CAPS, obligatoriedad de los 5 colores Manchester (MTS), layouts y auth por roles.
  - **Enrique González:** Validación de PostgreSQL/PostGIS y creación de migraciones (`neighborhoods` espacial, `patients`, `triages`, `audit_logs` y `consultations`).
  - **Gabriel Pineda:** Modelos Eloquent, tests unitarios PostGIS/auditoría y code review de PRs hacia `develop`.

### Sesión 8 (06/11/2026 - PC Escritorio):
- **Evolución del Kit Agéntico:** Refactorización integral de `antigravity-laravel-kit` hacia una arquitectura modular agnóstica basada en Skills Globales (`laravel-workflow-init`, `analisis-laravel`, `planificacion-laravel`, `deploy-laravel`) instaladas en `~/.gemini/config/skills/`.
- **Integración Multiagente Transversal:** Adopción del flujo SDD de 4 roles (Coordinator, Planner, Implementer, Reviewer) con soporte nativo en OpenCode (`.opencode/agents/`), Claude Code (`CLAUDE.md`) y Google Antigravity (`AGENTS.md` y `.agents/`).
- **Especificaciones Técnicas por Módulos:** Eliminación del esquema de specs aisladas por HU; estandarización en `docs/specs/<modulo>/spec.md` y directivas transversales en `docs/specs/global_spec.md`.
- **Setup e Inicialización de Centinela:** Generación completa de artefactos en `../Centinela`:
  - `AGENTS.md` y `CLAUDE.md` adaptados a PHP 8.3, Host Local + Docker Postgres/PostGIS, PHPUnit 12, Livewire 4 y Tailwind v3.
  - Subagentes OpenCode en `.opencode/agents/` con comandos reales de test (`php artisan test`).
  - `docs/specs/global_spec.md` con arquitectura Edge-to-Hub, RBAC 4 roles, protocolo Manchester MTS y auditoría inmutable.
  - Reglas y skills locales en `.agents/` con prohibición estricta de auto-merge hacia `develop` y auditoría de PRs de colaboradores (Valeria y Enrique).

### Sesión 9 (07/11/2026 - PC Escritorio):
- **Slash Commands Nativos para Claude Code:** Creación de `.claude/commands/desarrollo-tarea.md` y `.claude/commands/auditoria.md` en el repositorio de código `centinela` y adición de stubs al kit global.
- **Creación de `docs/backlog.md` (Espejo Fiel y Exhaustivo de Jira Cloud):** Publicación del backlog operativo con fichas de ingeniería completas para el Sprint 2 (`CEN-11` a `CEN-16`):
  - Modelos y migraciones detalladas: `neighborhoods` (geometría PostGIS 4326), `patients`, `triages`, `triage_audit_logs` (inmutable) y `consultations`.
  - Enum `UserRole` en PHP 8.3 con 4 roles y Policies desacopladas.
  - Paleta exacta MTS (5 colores) y SVGs vectoriales.
  - Criterios Gherkin y Definition of Done (DoD) para eliminar cualquier riesgo de alucinación agéntica.
- **Formalización de la Regla de Persistencia Dual en Skills Globales:**
  - Actualización de `antigravity-laravel-kit` (`planificacion-laravel`, `analisis-laravel`, `deploy-laravel` y `stubs/docs/backlog.md.stub`).
  - Obligatoriedad de sincronizar `docs/backlog.md` como espejo local en Git cada vez que se planifique en Jira Cloud, garantizando autonomía total y cero alucinaciones para los colaboradores (Valeria y Enrique) y agentes locales (Claude Code, OpenCode).
  - Publicación y sincronización de cambios en `origin/main` (`b5ca1f2`).

### Sesión 10 (11/11/2026 - PC Escritorio):
- **Alineación de Calendario Final hacia la Defensa (08/12/2026):**
  - Consenso grupal de fecha inamovible de presentación del proyecto: **08 de Diciembre de 2026**.
  - Programación de **1 semana previa de Code Freeze y QA exhaustivo** (Sprint 8: del 02 al 08 de diciembre) sin cambios arquitectónicos ni de código crítico.
- **Definición del Prototipo Funcional (Martes 17/11/2026):**
  - Alcance: **Core Clínico Local Completo** (Cierre de Sprint 2 con persistencia y tests + Sprint 3 Triage Manchester interactivo con Clinical Override inmutable + Cola Médica reactiva en Livewire con llamada de pacientes).
- **Carga Masiva y Sincronización en Jira Cloud (`CEN`, Tablero 102):**
  - Creación de 6 Sprints ágiles: Sprint 3 (`220`), Sprint 4 (`221`), Sprint 5 (`222`), Sprint 6 (`223`), Sprint 7 (`224`) y Sprint 8 (`225`).
  - Creación de 6 Épicas: `CEN-18` a `CEN-23`.
  - Creación de 9 Historias de Usuario: `CEN-24` (HU02), `CEN-25` (HU09), `CEN-26` (HU03), `CEN-27` (HU04), `CEN-28` (HU05), `CEN-29` (HU06), `CEN-30` (HU07), `CEN-31` (HU08), `CEN-32` (HU10) y `CEN-33` (HU11).
  - Creación y asignación de 42 subtareas técnicas (`CEN-34` a `CEN-71`) con estimación nativa en Story Points y horas cátedra de acuerdo al Plan de Trabajo.
- **Actualización Integral de `docs/backlog.md` (Espejo Local para Agentes):**
  - Redacción exhaustiva de todas las fichas de ingeniería de Sprints 3 al 8 en `centinela/docs/backlog.md`, asegurando que los asistentes agénticos de Valeria Budiño (Claude Code) y Maximiliano González (Antigravity / OpenCode) dispongan de modelos, rutas, reglas de validación, colores MTS, criterios Gherkin y Definition of Done para operar con autonomía y sin alucinaciones sin requerir credenciales de Jira Cloud.

### Sesión 11 (13/11/2026 - PC Escritorio):
- **Cierre Efectivo del Sprint 2:**
  - Integración completa en `centinela` (`develop`) de PRs `#1` a `#6` (`CEN-12` Design System, `CEN-13` PostGIS, `CEN-17` Docker, `CEN-15` Auth/Roles, `CEN-14` Migraciones/Modelos/ERD y `CEN-16` Pruebas PostGIS/Inmutabilidad/RBAC) con 111 tests PHPUnit pasando.
  - Transición de Épica `CEN-2` a `Listo` en Jira Cloud (Sprint `187` cerrado).
- **Auditoría Inicial de Sprint 3 y Preparación de Daily (09:00 hs):**
  - Revisión de **PR #7 (`CEN-35`, árbol Manchester MTS)** de Enrique González con solicitud de 3 ajustes puntuales en `EvaluatePatient.php` (`with('neighborhood')`, `$this->authorize('access-triage')`, y `?Patient $patient = null`).
  - Acuerdo de acotar el Hito del **Martes 17/11** al cierre completo de **Sprint 3** (incluyendo scope de ordenamiento en `Triage` para `CEN-41`), iniciando la UI visual de Cola Médica (`CEN-42`/`CEN-43`) el 18/11 en Sprint 4.
  - Generación de guía imprimible de 4 páginas en Google Docs con fotografía ejecutiva, guion timeboxeado de 15 min, 4 validaciones técnicas Sí/No y explicación simple de tareas/correcciones para Valeria y Enrique.
  - Limpieza de doble instancia de Alpine.js en `centinela` (`develop`) delegando la inicialización a `@livewireStyles` / `@livewireScripts` en `layouts/app.blade.php`.

### Sesión 12 (16/11–17/11/2026 - PC Escritorio):
- **Cierre Efectivo del Sprint 3 (`CEN-18` / Sprint `220`):**
  - Integración completa en `develop` hasta PR #15 (`CEN-34` a `CEN-41`): formulario de admisión, 105 barrios PostGIS con autocompletado, ticket digital/80 mm, Clinical Override con justificación diferida e inmutabilidad de `triage_audit_logs`, y scopes de cola ordenada MTS (`262 tests` PHPUnit en verde).
  - Rotación del Sprint 3 hacia `docs/backlog_archive.md` y activación de Sprint 4 en `docs/backlog.md`.

### Sesión 13 (18/11/2026 - PC Escritorio):
- **Auditoría de Flujo y Planificación Bugfix Sprint 4 (`CEN-72`):**
  - Revisión integral de UX/flujo junto al relevamiento empírico del CAPS Codda (`Analisis_Entrevista_CAPS_Codda.md`): confirmación de que enfermería sí admite pacientes en territorio.
  - Creación en Jira Cloud de la Historia `CEN-72` (21 SP) y subtareas `CEN-73` a `CEN-78` en Sprint 4 (`221`), y adaptación de `CEN-42`, `CEN-43`, `CEN-44`, `CEN-46` y `CEN-47`.
  - Actualización de `centinela/docs/backlog.md`, `docs/specs/{auth,pacientes,triage,global_spec}.md`, Notion y bóveda Obsidian (`Memoria`).

