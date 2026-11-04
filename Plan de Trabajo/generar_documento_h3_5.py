import os
import subprocess

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_HTML = os.path.join(PROJECT_DIR, "Grupo_3_Especificacion_y_Validacion_de_Requerimientos.html")
OUTPUT_PDF = os.path.join(PROJECT_DIR, "Grupo_3_Especificacion_y_Validacion_de_Requerimientos.pdf")
OUTPUT_DOCX = os.path.join(PROJECT_DIR, "Grupo_3_Especificacion_y_Validacion_de_Requerimientos.docx")

html_content = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Documento de Especificación y Validación de Requerimientos - Grupo N° 3</title>
<style>
    @page {
        size: A4 portrait;
        margin: 2.5cm 2cm 2cm 2.5cm;
    }
    body {
        font-family: 'Calibri', 'Liberation Sans', sans-serif;
        font-size: 10.5pt;
        line-height: 1.4;
        color: #1e293b;
        margin: 0;
        padding: 0;
    }
    .cover-page {
        text-align: center;
        page-break-after: always;
        padding-top: 50px;
    }
    .institution {
        font-size: 13pt;
        font-weight: bold;
        color: #003366;
        text-transform: uppercase;
        margin-bottom: 5px;
    }
    .sub-institution {
        font-size: 11pt;
        color: #475569;
        margin-bottom: 25px;
    }
    .career {
        font-size: 12pt;
        font-weight: bold;
        color: #1e293b;
        margin-bottom: 60px;
    }
    .doc-title {
        font-size: 21pt;
        font-weight: bold;
        color: #003366;
        border-top: 3px solid #003366;
        border-bottom: 3px solid #003366;
        padding: 18px 0;
        margin: 40px 0 20px 0;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .project-name {
        font-size: 14pt;
        font-weight: bold;
        color: #0284c7;
        margin-bottom: 80px;
    }
    .info-box {
        margin: 0 auto;
        width: 85%;
        text-align: left;
        border-left: 4px solid #003366;
        padding: 12px 20px;
        background-color: #f8fafc;
        font-size: 10.5pt;
    }
    .info-box p {
        margin: 6px 0;
    }
    .page-break {
        page-break-after: always;
    }
    h1 {
        color: #003366;
        font-size: 15pt;
        font-weight: bold;
        border-bottom: 2px solid #003366;
        padding-bottom: 4px;
        margin-top: 28px;
        margin-bottom: 12px;
        page-break-after: avoid;
    }
    h2 {
        color: #0f172a;
        font-size: 12pt;
        font-weight: bold;
        margin-top: 20px;
        margin-bottom: 8px;
        page-break-after: avoid;
    }
    h3 {
        color: #334155;
        font-size: 11pt;
        font-weight: bold;
        margin-top: 14px;
        margin-bottom: 6px;
        page-break-after: avoid;
    }
    p {
        margin: 0 0 10px 0;
        text-align: justify;
    }
    ul, ol {
        margin: 0 0 12px 0;
        padding-left: 24px;
    }
    li {
        margin-bottom: 5px;
        text-align: justify;
    }
    table {
        width: 100%;
        border-collapse: collapse;
        margin: 15px 0;
        font-size: 9.5pt;
        page-break-inside: avoid;
    }
    th, td {
        border: 1px solid #cbd5e1;
        padding: 7px 9px;
        text-align: left;
        vertical-align: top;
    }
    th {
        background-color: #003366;
        color: #ffffff;
        font-weight: bold;
    }
    tr:nth-child(even) {
        background-color: #f8fafc;
    }
    .callout {
        background-color: #eff6ff;
        border-left: 4px solid #2563eb;
        padding: 10px 14px;
        margin: 12px 0;
        font-size: 10pt;
    }
    .badge {
        display: inline-block;
        padding: 2px 7px;
        font-size: 8.5pt;
        font-weight: bold;
        border-radius: 4px;
        color: #fff;
    }
    .badge-critical { background-color: #dc2626; }
    .badge-high { background-color: #ea580c; }
    .badge-med { background-color: #0284c7; }
</style>
</head>
<body>

<div class="cover-page">
    <div class="institution">Universidad Tecnológica Nacional</div>
    <div class="sub-institution">Facultad Regional Resistencia – Extensión Áulica Formosa<br>Instituto Politécnico Formosa "Dr. Alberto Marcelo Zorrilla"</div>
    <div class="career">Tecnicatura Universitaria en Programación (TUP)</div>
    
    <div class="doc-title">Documento de Especificación y Validación de Requerimientos</div>
    <div class="project-name">Proyecto: "Centinela – Triage Digital y Alerta Epidemiológica para CAPS"</div>
    
    <div class="info-box">
        <p><strong>Cátedra:</strong> Trabajo Final Integrador (TFI)</p>
        <p><strong>Equipo Docente:</strong> Mg. Federico Horacio Britez & Lic. Eduardo Roig</p>
        <p><strong>Grupo de Trabajo:</strong> Grupo N° 3</p>
        <p><strong>Integrantes:</strong></p>
        <ul>
            <li>Pineda, Antonio Gabriel (Desarrollador Full Stack, Analítica Geoespacial & QA)</li>
            <li>Budiño, Valeria (Desarrolladora Frontend & UX/UI)</li>
            <li>González, Enrique Maximiliano (Desarrollador Backend & Arquitectura de Datos)</li>
        </ul>
        <p><strong>Hito de Proyecto:</strong> Hito 3 – Relevamiento, Especificación y Validación de Requerimientos</p>
        <p><strong>Fecha y Versión:</strong> Noviembre de 2026 – Versión 1.0.0 Oficial</p>
    </div>
</div>

<h1>1. Introducción y Propósito del Documento</h1>
<p>El presente documento constituye la especificación formal y consolidada de los requerimientos de software, reglas de negocio, restricciones de ingeniería y contrastación empírica para el proyecto <strong>"Centinela"</strong> (<em>Sistema de Gestión de Triage Digital y Alerta Temprana Epidemiológica para Centros de Atención Primaria de la Salud</em>).</p>
<p>Su propósito es formalizar los acuerdos de alcance clínico y técnico alcanzados entre el equipo de desarrollo, los informantes clave del sistema público de salud de Formosa y la cátedra de Trabajo Final Integrador de la Tecnicatura Universitaria en Programación (UTN FRRe / IPP), sirviendo como base de diseño y construcción para los Sprints de desarrollo.</p>

<h2>1.1. Alcance General del Sistema</h2>
<p>El sistema implementa una <strong>arquitectura distribuida Edge-to-Hub</strong> desacoplada en dos capas operativas:</p>
<ol>
    <li><strong>Nodos Periféricos On-Premise (Nivel CAPS):</strong> Despliegue en red de área local (LAN) en cada centro de salud con operatividad <em>Offline-First</em> (Laravel 13.x + PostgreSQL 16 local). Automatiza la admisión, la clasificación Manchester (MTS) en 5 colores, la gestión reactiva de sala de espera y la atención médica con <em>Clinical Override</em> auditado, confinando los datos nominales de pacientes físicamente en la sala.</li>
    <li><strong>Hub Analítico Central (Nivel Ministerial y Epidemiológico):</strong> Microservicio en Python (FastAPI + Scikit-Learn + PostGIS) que ingesta eventos de telemetría disociados, los correlaciona con datos climáticos de la API Open-Meteo y genera alertas tempranas y mapas de calor interactivos en Leaflet.js para vigilancia sanitaria.</li>
</ol>

<div class="callout">
    <strong>Marco Legal y Regulatorio:</strong> Conforme a la <strong>Ley Nacional N° 25.326 de Protección de Datos Personales</strong>, los datos médicos filiatorios (DNI, nombres, historias clínicas) quedan estrictamente aislados en la base de datos local del centro de salud. A la red WAN únicamente se transmiten métricas analíticas agregadas e irreversibles.
</div>

<div class="page-break"></div>

<h1>2. Informe de Relevamiento Empírico de Campo (CAPS "Dr. Luis María Codda")</h1>
<p>Como actividad central para la extracción y validación de necesidades reales, el equipo implementó un instrumento estructurado de recolección de datos en terreno, relevando el funcionamiento de guardia activa del primer nivel de atención.</p>

<h2>2.1. Ficha Operativa del Establecimiento Relevado</h2>
<ul>
    <li><strong>Centro de Salud:</strong> CAPS "Dr. Luis María Codda" (Centro de referencia del Distrito Sanitario N° 1).</li>
    <li><strong>Ubicación Territorial:</strong> Barrio Bernardino Rivadavia (Lote 4), Formosa Capital.</li>
    <li><strong>Informante Clave:</strong> Profesional de enfermería de guardia activa.</li>
    <li><strong>Dotación por Turno:</strong> 9 integrantes (médicos, enfermeros, administrativos, odontólogos y farmacéuticos).</li>
    <li><strong>Volumen de Demanda:</strong> 35 pacientes en guardia regular; se duplica o triplica durante brotes epidémicos de dengue o afecciones respiratorias estacionales.</li>
</ul>

<h2>2.2. Hallazgos Críticos y Diagnóstico de Necesidades</h2>
<table>
    <thead>
        <tr>
            <th style="width: 28%;">Eje Relevado</th>
            <th style="width: 38%;">Situación Diagnosticada en CAPS</th>
            <th style="width: 34%;">Impacto Técnico en Centinela</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>Doble Carga de Registros</strong></td>
            <td>Convivencia forzada entre planillas manuales en papel y el sistema provincial SIGHO 4.0. Ante caídas de red o cortes eléctricos se trabaja en papel y luego se debe realizar una doble carga manual que satura al personal.</td>
            <td>Valida la arquitectura <strong>Edge-to-Hub Offline-First</strong>: el sistema local opera en la LAN sin depender de internet y sincroniza en segundo plano mediante <em>Outbox Pattern</em> al restablecerse la red.</td>
        </tr>
        <tr>
            <td><strong>Triage No Protocolizado</strong></td>
            <td>La enfermería clasifica urgencias basándose en experiencia empírica individual sin contar con un protocolo clínico formal escrito ni baremos objetivos.</td>
            <td>Se confirma como crítico estandarizar el <strong>Sistema Manchester de Triage (MTS)</strong> con árboles de decisión en 5 niveles y tiempos máximos de espera.</td>
        </tr>
        <tr>
            <td><strong>Sala de Espera y Ansiedad</strong></td>
            <td>Los pacientes desconocen el orden clínico de atención; asumen orden de llegada y reclaman continuamente a enfermería interrumpiendo la labor asistencial.</td>
            <td>Diseño de un <strong>Monitor Anónimo de Sala de Espera</strong> por código de turnos y colores MTS que reduce la incertidumbre sin exponer datos personales (Ley 25.326).</td>
        </tr>
        <tr>
            <td><strong>Discrepancias de Criterio Médico</strong></td>
            <td>Existen desacuerdos periódicos entre el criterio de recepción/enfermería y el diagnóstico del médico tratante.</td>
            <td>Implementación del <strong>Clinical Override</strong>: el médico puede cambiar la prioridad del triage pero con justificación obligatoria y registro en bitácora inmutable (<code>triage_audit_logs</code>).</td>
        </tr>
        <tr>
            <td><strong>Brotes de Dengue (Ficha SFI)</strong></td>
            <td>Durante la temporada estival se produce una sobrecarga crítica por la confección manual de la Ficha de Síndrome Febril Inespecífico (SFI).</td>
            <td>El módulo analítico extrae automáticamente las consultas febriles por barrio y clima, emitiendo telemetría epidemiológica sin carga administrativa manual.</td>
        </tr>
    </tbody>
</table>

<div class="page-break"></div>

<h1>3. Catálogo de Requerimientos Funcionales (RF)</h1>
<table>
    <thead>
        <tr>
            <th style="width: 10%;">ID</th>
            <th style="width: 25%;">Requerimiento</th>
            <th style="width: 50%;">Descripción Funcional y Criterio Técnico</th>
            <th style="width: 15%;">Prioridad</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>RF01</strong></td>
            <td>Gestión de Accesos y RBAC</td>
            <td>Autenticación en servidor local con 4 perfiles estrictos: Admisión, Enfermería de Triage, Médico de Guardia y Autoridad Sanitaria.</td>
            <td><span class="badge badge-critical">Crítica</span></td>
        </tr>
        <tr>
            <td><strong>RF02</strong></td>
            <td>Admisión y Georreferenciación</td>
            <td>Registro filiatorio (DNI, Nombre, Edad) y normalización geográfica obligatoria por barrio oficial de Formosa Capital para adscripción a Área Programática.</td>
            <td><span class="badge badge-critical">Crítica</span></td>
        </tr>
        <tr>
            <td><strong>RF03</strong></td>
            <td>Clasificación Manchester MTS</td>
            <td>Árbol de decisión determinístico que computa signos vitales y discriminadores clínicos asignando color (Rojo, Naranja, Amarillo, Verde, Azul) y tiempo límite.</td>
            <td><span class="badge badge-critical">Crítica</span></td>
        </tr>
        <tr>
            <td><strong>RF04</strong></td>
            <td>Gestión de Cola Médica</td>
            <td>Bandeja interactiva en consultorio médico ordenada por prioridad clínica y tiempo transcurrido (FIFO por color), con transiciones de estado en tiempo real.</td>
            <td><span class="badge badge-high">Alta</span></td>
        </tr>
        <tr>
            <td><strong>RF05</strong></td>
            <td>Cierre Clínico y Derivación</td>
            <td>Registro ágil del diagnóstico presuntivo (SFI/Sospecha Dengue, IRA) y registro de derivación a hospitales de referencia vía ambulancia SIPEC.</td>
            <td><span class="badge badge-high">Alta</span></td>
        </tr>
        <tr>
            <td><strong>RF06</strong></td>
            <td>Ingestión Meteorológica</td>
            <td>Consumo automatizado de la API abierta Open-Meteo para registrar temperatura media, humedad y lluvia diaria en Formosa Capital (-26.18, -58.17).</td>
            <td><span class="badge badge-med">Media</span></td>
        </tr>
        <tr>
            <td><strong>RF07</strong></td>
            <td>Motor Predictivo de Brotes</td>
            <td>Algoritmo en Python (Scikit-Learn) que procesa series temporales de consultas y clima para detectar anomalías estadísticas y categorizar riesgo barrial.</td>
            <td><span class="badge badge-high">Alta</span></td>
        </tr>
        <tr>
            <td><strong>RF08</strong></td>
            <td>Cartografía Geoespacial</td>
            <td>Visualización web interactiva con Leaflet.js y capas vectoriales GeoJSON de barrios de Formosa Capital con mapas de calor y coropletas de riesgo.</td>
            <td><span class="badge badge-high">Alta</span></td>
        </tr>
        <tr>
            <td><strong>RF09</strong></td>
            <td>Alertas Epidemiológicas</td>
            <td>Panel visual de notificaciones automáticas para autoridades ante incrementos de casos febriles por encima del umbral endémico barrial.</td>
            <td><span class="badge badge-med">Media</span></td>
        </tr>
        <tr>
            <td><strong>RF10</strong></td>
            <td>Reportes Estadísticos</td>
            <td>Módulo de generación de métricas asistenciales: tiempos de espera por color, volumen de atención y consolidado epidemiológico semanal.</td>
            <td><span class="badge badge-med">Media</span></td>
        </tr>
        <tr>
            <td><strong>RF11</strong></td>
            <td>Clinical Override Auditado</td>
            <td>Capacidad del médico de reclasificar la prioridad asignada por MTS, registrando en bitácora inmutable (<code>triage_audit_logs</code>) usuario, motivo y fecha/hora.</td>
            <td><span class="badge badge-critical">Crítica</span></td>
        </tr>
        <tr>
            <td><strong>RF12</strong></td>
            <td>Telemetría Asíncrona</td>
            <td>Mecanismo de colas locales (<em>Outbox Pattern</em>) que disocia el evento clínico y lo despacha vía HTTPS a la API central con cabecera <code>X-CAPS-Key</code>.</td>
            <td><span class="badge badge-critical">Crítica</span></td>
        </tr>
    </tbody>
</table>

<div class="page-break"></div>

<h1>4. Catálogo de Requerimientos No Funcionales (RNF)</h1>
<table>
    <thead>
        <tr>
            <th style="width: 12%;">ID</th>
            <th style="width: 25%;">Dimensión / Norma</th>
            <th style="width: 63%;">Especificación Técnica y Estándar de Cumplimiento</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>RNF01</strong></td>
            <td>Privacidad y Seguridad Legal (Ley N° 25.326)</td>
            <td><strong>Aislamiento Físico y Disociación Irreversible:</strong> Los datos nominales identificatorios residen exclusivamente en la base de datos local del CAPS. El payload de telemetría hacia el nivel central es anónimo (ID de CAPS, código de barrio, grupo etario, color MTS y timestamp).</td>
        </tr>
        <tr>
            <td><strong>RNF02</strong></td>
            <td>Usabilidad y Ergonomía (ISO 9241)</td>
            <td>Interfaz responsiva maquetada con TailwindCSS y componentes reactivos Livewire. Formulario de triage optimizado para completarse en menos de 60 segundos en una sola pantalla.</td>
        </tr>
        <tr>
            <td><strong>RNF03</strong></td>
            <td>Rendimiento y Reactividad</td>
            <td>Tiempo de respuesta del árbol de clasificación Manchester inferior a 1,5 segundos. Actualización reactiva de las colas médicas en tiempo real sin recarga completa de página.</td>
        </tr>
        <tr>
            <td><strong>RNF04</strong></td>
            <td>Sustentabilidad y Green Software</td>
            <td>Optimización de consultas espaciales mediante índices GiST en PostGIS, compresión de payloads JSON y almacenamiento en caché de respuestas climáticas para minimizar cómputo y energía.</td>
        </tr>
        <tr>
            <td><strong>RNF05</strong></td>
            <td>Seguridad y Confiabilidad (OWASP Top 10)</td>
            <td>Protección nativa contra CSRF, XSS e inyecciones SQL en Laravel. Validación de esquemas con Pydantic en FastAPI y autenticación de nodos mediante API Keys en cabecera (<code>X-CAPS-Key</code>).</td>
        </tr>
        <tr>
            <td><strong>RNF06</strong></td>
            <td>Disponibilidad Offline-First</td>
            <td>Arquitectura Edge-to-Hub desacoplada: ante fallas de la conectividad provincial a internet, el nodo local del efector mantiene el 100% de operatividad en admisión, triage y consultorio médico.</td>
        </tr>
    </tbody>
</table>

<h1>5. Reglas de Negocio (RN) y Restricciones (RES)</h1>

<h2>5.1. Reglas de Negocio</h2>
<ul>
    <li><strong>RN01 - Clasificación MTS Determinística:</strong> La asignación de prioridad responde estrictamente a la matriz Manchester de 5 niveles: Nivel 1 (Rojo: Inmediato / 0 min), Nivel 2 (Naranja: Muy urgente / 10 min), Nivel 3 (Amarillo: Urgente / 60 min), Nivel 4 (Verde: Poco urgente / 120 min) y Nivel 5 (Azul: No urgente / 240 min).</li>
    <li><strong>RN02 - Prioridad Estricta en Sala de Espera:</strong> El orden de atención médica prioriza obligatoriamente el código de color MTS (gravedad clínica). Ante igualdad de color, se ordena por tiempo transcurrido en espera (FIFO).</li>
    <li><strong>RN03 - Protocolo de Override con Justificación Obligatoria:</strong> Toda reclasificación médica manual debe justificar el motivo clínico; en casos de extrema urgencia se permite justificación diferida pero debe completarse antes del cierre del turno de guardia.</li>
    <li><strong>RN04 - Soberanía y Confinamiento de Datos Clínicos:</strong> Ningún registro que vincule nombre o DNI con una condición de salud puede transmitirse fuera de la red física local del CAPS.</li>
    <li><strong>RN05 - Georreferenciación Obligatoria:</strong> El registro de ingreso requiere seleccionar el barrio oficial normalizado del paciente para permitir la delimitación por área programática y el cruce analítico.</li>
</ul>

<h2>5.2. Restricciones del Proyecto</h2>
<ul>
    <li><strong>RES01 - Restricción Legal:</strong> Cumplimiento pleno de la Ley Nacional N° 25.326 de Protección de Datos Personales de la República Argentina.</li>
    <li><strong>RES02 - Restricción de Infraestructura:</strong> Operación garantizada en condiciones de conectividad inestable o nula en centros de salud barriales (arquitectura <em>Offline-First</em>).</li>
    <li><strong>RES03 - Restricción Tecnológica:</strong> Core local en PHP 8.3 / Laravel 13 con Livewire y PostgreSQL 16; microservicio analítico en Python 3.12 / FastAPI con PostGIS y Scikit-Learn; visualización en Leaflet.js.</li>
    <li><strong>RES04 - Cómputo Académico:</strong> Dedicación reglamentaria de 95 horas por alumno (285 horas globales de equipo) estructuradas en 8 Sprints de desarrollo ágil con tableros Kanban en Jira.</li>
</ul>

<div class="page-break"></div>

<h1>6. Matriz de Trazabilidad y Validación de Requerimientos</h1>
<p>La siguiente matriz evidencia la consistencia entre las necesidades relevadas en el CAPS, su especificación funcional y su correspondencia en el Backlog de Jira del proyecto:</p>

<table>
    <thead>
        <tr>
            <th style="width: 28%;">Necesidad Relevada en Terreno</th>
            <th style="width: 14%;">Requerimiento</th>
            <th style="width: 16%;">Historia Jira</th>
            <th style="width: 27%;">Criterio de Validación</th>
            <th style="width: 15%;">Estado</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Diferenciación de tareas entre enfermería, administración y médicos</td>
            <td>RF01 / RNF05</td>
            <td>HU00 / CEN-3</td>
            <td>Matriz RBAC en 4 roles y autenticación local</td>
            <td><strong style="color: #16a34a;">Validado</strong></td>
        </tr>
        <tr>
            <td>Adscripción por Área Programática y domicilio del paciente</td>
            <td>RF02 / RN05</td>
            <td>HU01 / CEN-10</td>
            <td>Selector de barrios normalizado con capas PostGIS</td>
            <td><strong style="color: #16a34a;">Validado</strong></td>
        </tr>
        <tr>
            <td>Estandarización del triage sin protocolo escrito formal</td>
            <td>RF03 / RN01</td>
            <td>HU02</td>
            <td>Árbol Manchester de 5 colores y tiempos límite</td>
            <td><strong style="color: #16a34a;">Validado</strong></td>
        </tr>
        <tr>
            <td>Incertidumbre y reclamos en sala de espera</td>
            <td>RF04 / RN02</td>
            <td>HU03</td>
            <td>Monitor anónimo de turnos por código y color MTS</td>
            <td><strong style="color: #16a34a;">Validado</strong></td>
        </tr>
        <tr>
            <td>Desacuerdos entre criterio de enfermería y médico de guardia</td>
            <td>RF11 / RN03</td>
            <td>HU09</td>
            <td>Clinical Override con auditoría inmutable en DB</td>
            <td><strong style="color: #16a34a;">Validado</strong></td>
        </tr>
        <tr>
            <td>Sobrecarga por confección manual de Ficha SFI (Dengue)</td>
            <td>RF05 / RF06 / RF07</td>
            <td>HU04 / HU05</td>
            <td>Registro presuntivo ágil y telemetría automatizada</td>
            <td><strong style="color: #16a34a;">Validado</strong></td>
        </tr>
        <tr>
            <td>Caídas de conectividad y estrés por doble carga papel/sistema</td>
            <td>RF12 / RNF01 / RNF06</td>
            <td>HU06 / CEN-11</td>
            <td>Operación local autónoma y sincronización Outbox</td>
            <td><strong style="color: #16a34a;">Validado</strong></td>
        </tr>
    </tbody>
</table>

<h1>7. Conclusión y Firmas de Conformidad del Equipo</h1>
<p>La especificación de requerimientos plasmada en este documento ha sido contrastada tanto empíricamente con el personal de salud como técnicamente entre los miembros del equipo y la cátedra de Trabajo Final Integrador. La arquitectura Edge-to-Hub y el modelado resultante brindan una respuesta robusta, segura y ética a la problemática de la atención primaria en Formosa Capital.</p>

<table style="border: none; margin-top: 50px;">
    <tr style="background: none;">
        <td style="border: none; text-align: center; width: 33%;">
            ____________________________<br>
            <strong>Antonio Gabriel Pineda</strong><br>
            Desarrollador Full Stack & QA
        </td>
        <td style="border: none; text-align: center; width: 33%;">
            ____________________________<br>
            <strong>Valeria Budiño</strong><br>
            Desarrolladora Frontend & UX/UI
        </td>
        <td style="border: none; text-align: center; width: 33%;">
            ____________________________<br>
            <strong>Enrique Maximiliano González</strong><br>
            Desarrollador Backend & Datos
        </td>
    </tr>
</table>

</body>
</html>
"""

with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"HTML generado en: {OUTPUT_HTML}")

# Generar PDF mediante Chromium
chrome_cmd = [
    "chromium",
    "--headless",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={OUTPUT_PDF}",
    OUTPUT_HTML
]
subprocess.run(chrome_cmd, check=True)
print(f"PDF generado en: {OUTPUT_PDF}")

# Generar DOCX mediante Pandoc
pandoc_cmd = [
    "pandoc",
    OUTPUT_HTML,
    "-o",
    OUTPUT_DOCX
]
subprocess.run(pandoc_cmd, check=True)
print(f"DOCX generado en: {OUTPUT_DOCX}")
