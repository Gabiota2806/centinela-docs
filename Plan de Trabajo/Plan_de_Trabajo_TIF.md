# PLAN DE TRABAJO – TRABAJO FINAL INTEGRADOR (TFI)
**Tecnicatura Universitaria en Programación (TUP) – Plan 2024**  
**Universidad Tecnológica Nacional – Facultad Regional Resistencia**  
**Extensión Áulica Formosa Capital – Instituto Politécnico Formosa (IPP)**  
**Cátedra:** Trabajo Final Integrador  

---

## 1. DATOS DE LOS ALUMNOS

| Apellido y Nombres | DNI Nº | Legajo UTN Nº | Correo Electrónico |
| :--- | :---: | :---: | :--- |
| **Budiño, Valeria** | 39.939.318 | 3590 | b.valeria.02@gmail.com |
| **González, Enrique Maximiliano** | 45.902.505 | 30600 | maxienrique829@gmail.com |
| **Pineda, Antonio Gabriel** | 41.606.771 | 30615 | gabrielp2806@gmail.com |

### Lugar de Realización del TFI
- **Ámbito Institucional:** Red de Centros de Atención Primaria de la Salud (CAPS) – Sistema de Salud Pública de Formosa Capital.
- **Modalidad del Proyecto:** Propuesta de Innovación Tecnológica de Impacto Social e Inventiva Propia (enmarcada en el Reglamento de Estudio y Diseño Curricular de la TUP, con aval docente de la cátedra de Trabajo Final Integrador).

---

## 2. TÍTULO DEL PROYECTO
> **“Sistema de Gestión de Triage Digital y Alerta Temprana Epidemiológica para Centros de Atención Primaria de la Salud (CAPS)”**

### Breve Descripción de la Organización / Contexto de Aplicación
Los Centros de Atención Primaria de la Salud (CAPS) constituyen el primer nivel de contacto entre la comunidad y el sistema de salud pública en la ciudad de Formosa. Distribuidos estratégicamente en los diversos barrios (tales como Circuito Cinco, San Miguel, La Nueva Formosa, San Francisco, entre otros), estos centros absorben una alta demanda diaria de atención espontánea, guardia médica y seguimiento preventivo. La solución propuesta se concibe como una herramienta tecnológica abierta e interoperable para modernizar la gestión operativa de estos centros y robustecer la capacidad de respuesta sanitaria comunitaria.

---

## 3. ANTECEDENTES Y DESCRIPCIÓN DEL PROYECTO

### 3.1. Enunciado del Problema
En los Centros de Atención Primaria de la Salud de Formosa se evidencian dos problemáticas críticas fuertemente interconectadas:

1. **Saturación y desorganización en salas de espera:** La ausencia de herramientas sistematizadas de triage inicial provoca que la asignación de turnos de consulta se realice por orden de llegada y no por severidad clínica. Esto genera demoras inadmisibles en la atención de casos urgentes, incertidumbre en los pacientes e ineficiencia en la administración del tiempo de los profesionales médicos.
2. **Detección tardía de brotes epidemiológicos:** Enfermedades estacionales vectoriales como el Dengue (de alto impacto endémico y recurrente en la región subtropical de Formosa) y virosis respiratorias agudas suelen detectarse epidemiológicamente de forma tardía, cuando el pico de contagios ya colapsó las salas de guardia. Actualmente no existe un cruce sistematizado e informatizado entre el motivo de consulta barrial y las condiciones climáticas predisponentes (temperaturas elevadas y acumulados de precipitaciones que favorecen la eclosión del mosquito *Aedes aegypti*).

### 3.2. Enunciado de la Solución
Desarrollo e implementación de una **plataforma web distribuida con arquitectura Edge-to-Hub** que articula dos niveles sinérgicos:

1. **Nodos Operativos Periféricos (Servidor On-Premise en cada CAPS):** Despliegue en red interna local (LAN) que permite al personal de salud en mesa de entrada, enfermería y consultorios operar con total autonomía clínica y resiliencia *offline-first*. Mediante la aplicación sistematizada del **Sistema Manchester de Triage (MTS)**, el sistema clasifica de forma automática e inmediata al paciente en uno de 5 niveles estandarizados por colores (Rojo, Naranja, Amarillo, Verde, Azul), generando una cola de atención médica priorizada en tiempo real. Concebido como un **Sistema de Soporte a la Decisión Clínica (CDSS)**, la plataforma respeta la soberanía del criterio médico permitiendo el **Clinical Override (reclasificación manual inmediata)** con trazabilidad inmutable y justificación diferida para situaciones críticas de riesgo vital. Todos los datos filiatorios (DNI, nombres, historias clínicas) quedan confinados físicamente en el servidor de la sala.
2. **Hub Analítico Central (Nivel Ministerial y Epidemiológico):** Microservicio central desarrollado en Python (FastAPI) que recibe mediante una API REST segura (`POST /api/v1/telemetry`) eventos de telemetría completamente disociados y anonimizados emitidos por los CAPS. Estos datos se integran con variables meteorológicas provistas por la **API Open-Meteo**, procesándose mediante algoritmos de **Machine Learning (Scikit-Learn)** para la detección de anomalías y cálculo del riesgo de brotes en Formosa Capital, representados en un dashboard geoespacial interactivo (**Leaflet.js + PostGIS**).

### 3.3. Enunciado de los Requerimientos

#### Requerimientos Funcionales (RF)
- **RF01 - Gestión de Usuarios y Control de Acceso (RBAC) con Ámbito de Nodo:** Autenticación segura en el servidor local de cada CAPS y asignación estricta de 4 roles diferenciados:
  1. *Personal de Mesa de Entrada / Admisión (Local CAPS):* Carga de datos filiatorios (DNI, Nombre, Barrio de residencia oficial) y derivación a triage.
  2. *Enfermería de Triage (Local CAPS):* Toma de signos vitales, ejecución del algoritmo MTS y aplicación justificada de *Clinical Override*.
  3. *Profesional Médico de Guardia (Local CAPS):* Gestión de sala de espera priorizada, atención y registro de diagnóstico presuntivo.
  4. *Nivel Central / Autoridad Sanitaria y Epidemiológica (Ministerio):* Supervisión integral de la red, consulta de mapas epidemiológicos consolidados y recepción de alertas predictivas sin acceso a datos identificatorios.
- **RF02 - Registro y Ficha de Ingreso de Pacientes:** Registro asistido de datos demográficos esenciales (DNI, Nombre, Edad, Barrio de residencia de Formosa Capital, Teléfono) y antecedentes clínicos relevantes.
- **RF03 - Clasificación Automatizada de Triage (MTS):** Algoritmo de árbol de decisión basado en el Sistema Manchester que evalúa síntomas y signos vitales, asignando automáticamente el nivel de prioridad (1-Rojo a 5-Azul) y tiempo máximo recomendado de espera.
- **RF04 - Gestión de Cola de Atención Médica en Tiempo Real:** Visualización interactiva para médicos de la lista de espera ordenada por prioridad clínica y tiempo transcurrido, permitiendo el llamado y cambio de estado del paciente (En Espera, En Consulta, Atendido, Derivado).
- **RF05 - Cierre de Consulta y Registro Diagnóstico:** Registro ágil del diagnóstico presuntivo por parte del médico (ej. Síndrome Febril Inespecífico / Sospecha Dengue, Infección Respiratoria Aguda) para alimentar el módulo analítico.
- **RF06 - Ingestión de Datos Meteorológicos:** Consumo programado y automatizado de la API externa Open-Meteo para obtener temperatura media, humedad relativa y volumen de precipitaciones diarias en las coordenadas de Formosa Capital (-26.18, -58.17).
- **RF07 - Motor Predictivo de Alerta Epidemiológica:** Modelo en Python (Scikit-Learn) en el hub central que procesa la serie temporal de consultas por barrio y clima previo para detectar anomalías estadísticas y clasificar el riesgo de brote (Bajo, Moderado, Alto).
- **RF08 - Visualización Geoespacial Barrial Híbrida:** Mapeo interactivo mediante Leaflet.js con capas vectoriales GeoJSON que delimitan los barrios de Formosa Capital, visible integralmente para la autoridad ministerial y en modo lectura barrial para los profesionales de cada CAPS cuando cuentan con conectividad.
- **RF09 - Panel de Notificaciones y Alertas Sanitarias:** Generación de alertas visuales en el dashboard para autoridades de salud ante aumentos anómalos de consultas en barrios específicos de Formosa Capital.
- **RF10 - Reportes Estadísticos y Exportación:** Generación de reportes de tiempos de espera, distribución de niveles de triage y evolución epidemiológica semanal.
- **RF11 - Mecanismo de Clinical Override y Auditoría de Reclasificación:** Capacidad del personal de salud autorizado de modificar manualmente la prioridad asignada por el algoritmo Manchester, registrando en una bitácora inmutable el nivel sugerido, el nivel final adoptado, el usuario responsable, la fecha/hora y el motivo clínico (con selección de motivos rápidos predefinidos o justificación diferida para agilizar la respuesta en emergencias de riesgo de vida).
- **RF12 - Telemetría Epidemiológica Asíncrona y Resiliencia Offline:** Mecanismo de colas en segundo plano (*Laravel Queues / Outbox Pattern*) en cada servidor de CAPS que disocia los eventos de triage completados y los transmite a la API de FastAPI (`POST /api/v1/telemetry`) mediante HTTPS y cabecera de autenticación `X-CAPS-Key`. Ante cortes de internet, los eventos se almacenan en búfer local y se reintentan automáticamente con retroceso exponencial (*exponential backoff*) al restablecerse la conexión.

#### Requerimientos No Funcionales (RNF)
- **RNF01 - Protección de Datos Personales y Privacidad por Diseño (Ley N° 25.326):** Aislamiento físico de los datos identificatorios de los pacientes (DNI, nombres, domicilios exactos) en el servidor local de cada CAPS. El payload de telemetría enviado a la API central contiene exclusivamente identificador de CAPS, barrio oficial, grupo etario, color MTS, discriminador sintomático y timestamp, garantizando la disociación irreversible de la información clínica.
- **RNF02 - Usabilidad y Diseño Responsive:** Interfaz intuitiva y adaptada a dispositivos de escritorio y tabletas para facilitar la carga rápida en salas de espera y consultorios.
- **RNF03 - Rendimiento y Tiempos de Respuesta:** Tiempo de respuesta inferior a 1.5 segundos en la asignación de triage y actualización reactiva de colas sin necesidad de recarga manual de página.
- **RNF04 - Eficiencia y Sustentabilidad (Green Software):** Consultas SQL optimizadas e indexadas en PostgreSQL/PostGIS, almacenamiento en caché de respuestas meteorológicas y mínimo consumo de recursos de cómputo en el servidor.
- **RNF05 - Seguridad y Buenas Prácticas:** Protección contra vulnerabilidades comunes (OWASP Top 10): sanitización de entradas, prevención de inyecciones SQL/XSS, protección CSRF y autenticación de nodos periféricos mediante claves API (`X-CAPS-Key`).
- **RNF06 - Disponibilidad, Modularidad y Operatividad Offline-First:** Arquitectura desacoplada Edge-to-Hub donde los nodos locales de cada CAPS continúan operando al 100% en la red interna ante cortes del servicio de internet público, sin interrupción en la admisión, triage ni atención médica.

### 3.4. Tecnologías a Utilizar

| Tecnología | Nombre / Herramienta | Función en el Proyecto |
| :--- | :--- | :--- |
| **Backend Core** | **Laravel 13.x (PHP 8.3+)** | Gestión central de lógica de negocio, arquitectura MVC/Servicios, enrutamiento, controladores, seguridad, autenticación (Laravel Breeze) y APIs RESTful. |
| **Backend Analítico** | **Python 3.12+ (FastAPI)** | Microservicio especializado para la ejecución de algoritmos predictivos, correlación estadística y procesamiento de datos. |
| **Inteligencia Artificial / Análisis** | **Scikit-Learn / Pandas / NumPy** | Entrenamiento de modelos de Machine Learning (Random Forest / Detección de Anomalías), limpieza de series temporales y análisis epidemiológico. |
| **Frontend & Reactividad** | **Blade / Livewire 3 / Alpine.js** | Vistas dinámicas reactivas en tiempo real sin recarga completa de página, componentes de colas de triage y formularios interactivos. |
| **Maquetación & Estilos** | **TailwindCSS** | Sistema de diseño modular, accesible, responsive y adaptado a códigos de colores clínicos estandarizados. |
| **Gestor de Base de Datos** | **PostgreSQL 16+ con extensión PostGIS** | Base de datos relacional transaccional para entidades clínicas y ejecución de consultas geoespaciales espaciales avanzadas optimizadas. |
| **Visualización Geoespacial** | **Leaflet.js + OpenStreetMap** | Renderizado interactivo de mapas web, capas vectoriales barriales (GeoJSON) y visualización de mapas de calor (*Leaflet.heat*). |
| **APIs Externas** | **Open-Meteo API** | Proveedor de datos meteorológicos históricos y pronósticos de Formosa Capital, de acceso abierto y sin restricciones comerciales. |
| **Gestión y Organización** | **Jira Software** | Planificación y seguimiento ágil mediante tableros Kanban (tablero general del proyecto y tableros individuales). |
| **Control de Versiones** | **GitHub** | Repositorio centralizado de código fuente, gestión de ramas bajo GitFlow, control de versiones y registro de incidencias (*GitHub Issues*). |

---

### 3.5. Arquitectura de la Aplicación

![Figura 1: Arquitectura Distribuida Edge-to-Hub (Nodos On-Premise y Hub Central FastAPI)](assets/arquitectura_edge_to_hub.png)

```mermaid
flowchart TB
    subgraph CAPS_A["🏥 NODO LOCAL PERIFÉRICO (Servidor On-Premise en CAPS)"]
        direction TB
        subgraph Terminales_A["Terminales en Red Local (LAN)"]
            UI_Rec_A["Mesa de Entrada<br/>(Livewire/TailwindCSS)"]
            UI_Tri_A["Enfermería Triage MTS<br/>(Livewire/Alpine.js)"]
            UI_Med_A["Consultorio Médico<br/>(Livewire/Alpine.js)"]
        end

        subgraph Servidor_Local_A["Servidor Físico del CAPS"]
            Core_A["Laravel 13.x Core Local<br/>(Atención y Cola Clínica)"]
            DB_Local_A[("PostgreSQL 16 Local<br/>Pacientes, DNI y Consultas")]
            Outbox_A["Outbox Pattern / Cola Asíncrona<br/>(Laravel Queue Worker)"]
            Anon_Filter_A["Filtro de Anonimización<br/>(Disociación Ley 25.326)"]
        end

        Terminales_A <-->|"HTTP / Intranet Local"| Core_A
        Core_A <--> DB_Local_A
        Core_A -->|"Evento Triage Guardado"| Outbox_A
        Outbox_A --> Anon_Filter_A
    end

    subgraph Internet_Layer["🌐 Red WAN / Internet (Conectividad Intermitente)"]
        Anon_Payload["📦 Payload JSON Anonimizado<br/>{caps_id, barrio, grupo_etario, mts_color, sintomas, timestamp}<br/>Header: X-CAPS-Key"]
    end

    Anon_Filter_A -.->|"POST /api/v1/telemetry<br/>(Reintentos automáticos si hay red)"| Anon_Payload

    subgraph Central_Hub["🏢 HUB ANALÍTICO CENTRAL (Nivel Ministerial / Epidemiológico)"]
        direction TB
        API_Gateway["FastAPI Gateway (Python 3.12)<br/>(Validación Pydantic + X-CAPS-Key Auth)"]
        Central_DB[("PostgreSQL 16 + PostGIS Central<br/>(Capa Analítica Geoespacial)")]
        
        subgraph ML_Worker["Motor Epidemiológico & Predictivo"]
            OpenMeteo["Open-Meteo API<br/>(Clima Formosa)"]
            Model_ML["Scikit-Learn ML<br/>(Random Forest / Detección Anomalías)"]
        end

        subgraph Visores["Visualización Epidemiológica"]
            Dash_Central["Dashboard Ministerial Central<br/>(Leaflet.js + Mapa de Calor)"]
        end

        API_Gateway -->|"Persistencia Telemetría"| Central_DB
        OpenMeteo --> ML_Worker
        Central_DB <--> ML_Worker
        ML_Worker --> Central_DB
        Central_DB <--> Dash_Central
    end

    Anon_Payload --> API_Gateway

    %% Consulta en modo lectura desde CAPS si hay conectividad
    Dash_Central -.->|"GET /api/v1/epidemiology/barrio (Modo lectura si hay red)"| Servidor_Local_A
```

#### Descripción Técnica de la Arquitectura
La solución adopta una **Arquitectura Distribuida Edge-to-Hub (Nodos Periféricos On-Premise con Sincronización Asíncrona)**:
1. **Nodos Periféricos Locales (Servidor On-Premise en CAPS):** Cada centro de salud cuenta con una instancia física local de Laravel 13.x y PostgreSQL 16 conectada a la intranet del efector. Administra la admisión, el cálculo de triage MTS y la atención médica con independencia absoluta del estado de la conexión a internet (*Offline-First*).
2. **Aislamiento Físico y Privacidad por Diseño (Ley N° 25.326):** Los datos personales identificables del paciente (DNI, nombres, domicilio exacto) se almacenan exclusivamente en la base de datos local del efector y bajo ninguna circunstancia se transmiten al exterior.
3. **Mecanismo de Telemetría Asíncrona (Outbox Pattern):** Al completarse una atención clínica, un Job de Laravel encola un payload disociado (identificador de CAPS, barrio oficial de Formosa, grupo etario, color MTS, discriminador sintomático y fecha/hora). Si existe conectividad, se envía mediante `POST /api/v1/telemetry` a la API central con autenticación por clave API (`X-CAPS-Key`). Si el enlace de red falla, los eventos permanecen en el servidor local y se reintentan de forma automática con retroceso exponencial (*exponential backoff*).
4. **Hub Analítico Central (FastAPI + PostGIS):** Servicio centralizado que ingesta los eventos validados con Pydantic, los persiste en una base de datos central PostgreSQL 16 con extensión PostGIS y ejecuta los algoritmos de Machine Learning (Scikit-Learn) combinados con la serie climática de Open-Meteo.
5. **Panel Híbrido de Visualización:** Las autoridades de la Dirección de Epidemiología y del Ministerio acceden al mapa general de Formosa Capital con capas de calor y coropletas por barrio, mientras que el personal médico de cada CAPS puede consultar en modo lectura el semáforo epidemiológico de su área programática a través de su interfaz local cuando hay conectividad disponible.

---

### 3.6. Distribución de Módulos por Alumno

| Apellido y Nombre | Módulo Principal a Desarrollar | Responsabilidades Específicas |
| :--- | :--- | :--- |
| **Budiño, Valeria** | **Frontend, UX/UI & Portal Administrativo** | Diseño de interfaces en Figma, maquetación responsive con TailwindCSS, desarrollo del formulario interactivo de triage en Blade/Livewire, componentes UX para reclasificación rápida (Clinical Override) con justificación diferida, portal de administración y flujos de usabilidad. |
| **González, Enrique Maximiliano** | **Backend, Arquitectura de Datos & APIs** | Modelado de la base de datos PostgreSQL, configuración de PostGIS, diseño de la tabla de auditoría clínica de triage (`triage_audit_logs`), desarrollo de controladores y servicios en Laravel 13.x, endpoints RESTful e integración con el microservicio en Python. |
| **Pineda, Antonio Gabriel** | **Full Stack, Analítica Geoespacial & QA** | Desarrollo del dashboard médico en tiempo real con alertas de reordenamiento por override, integración de mapas interactivos Leaflet.js con capas barriales GeoJSON, modelo predictivo con Scikit-learn, análisis de casos de discrepancia algorítmica, testing integral y control de calidad. |

---

## 4. OBJETIVOS DEL PROYECTO

### Objetivo General
Desarrollar e implementar una plataforma web integral de gestión de triage asistido y alerta epidemiológica temprana para Centros de Atención Primaria de la Salud (CAPS), que optimice el flujo y priorización de la atención médica mediante el Sistema Manchester y permita la detección precoz de brotes de enfermedades estacionales mediante la correlación de consultas barriales con variables meteorológicas en la ciudad de Formosa.

### Objetivos Específicos
1. Diseñar e implementar un módulo de ingreso clínico asistido basado en el protocolo Manchester de 5 niveles, automatizando la clasificación de riesgo en sala de espera.
2. Construir un dashboard médico interactivo y reactivo para la visualización y llamado de pacientes en tiempo real según orden de prioridad clínica.
3. Modelar e implementar una base de datos relacional y geoespacial en PostgreSQL/PostGIS que garantice la integridad referencial y la eficiencia en consultas geográficas por barrio.
4. Desarrollar un motor analítico en Python con Scikit-Learn que consuma la API abierta Open-Meteo y detecte anomalías en consultas por síndrome febril inespecífico y afecciones respiratorias.
5. Implementar mapas geoespaciales interactivos en Leaflet.js que representen mediante coropletas y mapas de calor las zonas de riesgo epidemiológico en Formosa Capital.
6. Aplicar principios de privacidad por diseño (Ley Nacional N° 25.326) y prácticas de Green Software para minimizar la huella de cómputo del sistema.

---

## 5. TIEMPO ESTIMADO DE DURACIÓN DEL PROYECTO (EN HORAS)

- **Duración Total:** **285 horas**
- **Cómputo Reglamentario:** **95 horas de dedicación formal por alumno** (Equipo de 3 estudiantes: 95 hs × 3 = 285 hs).
- **Esquema de Ejecución:** **8 Sprints semanales** de dedicación continua, con una carga promedio de ~12 horas semanales por alumno (~2.4 hs diarias de trabajo técnico y control de calidad).

---

## 6. DESCRIPCIÓN DE LAS ETAPAS Y TAREAS

De acuerdo al esquema ágil acordado, el proyecto se organiza en **8 Sprints semanales**. Cada etapa cuenta con al menos cinco tareas específicas, su duración en horas, resultados esperados y asignación individual:

### Sprint 1 (Semana 1): Relevamiento, Análisis de Dominio y Diseño Arquitectónico
*Duración por alumno: 12 hs | Total Sprint: 36 hs*

| Tarea | Duración (HS) | Resultados Esperados | Responsable |
| :--- | :---: | :--- | :--- |
| **T1.1:** Relevamiento de procesos de atención y fichas de guardia en CAPS de Formosa. | 4 hs | Informe de relevamiento con flujos actuales de sala de espera. | Valeria Budiño |
| **T1.2:** Especificación formal de requerimientos funcionales y no funcionales. | 4 hs | Documento SRS con especificación detallada de RF y RNF. | Enrique M. González |
| **T1.3:** Estudio del árbol de decisión del Sistema Manchester de Triage (MTS). | 4 hs | Matriz clínica de discriminadores y síntomas guía de 5 niveles. | Antonio G. Pineda |
| **T1.4:** Diseño de arquitectura técnica del sistema y diagramas de componentes. | 4 hs | Diagramas arquitectónicos y definición de contratos de API. | Enrique M. González |
| **T1.5:** Diseño de wireframes y flujo de navegación de pantallas en Figma. | 4 hs | Prototipo visual de alta fidelidad validado para triage y médicos. | Valeria Budiño |
| **T1.6:** Recopilación de capas vectoriales GeoJSON de barrios de Formosa Capital. | 4 hs | Dataset vectorial validado de barrios y límites geográficos. | Antonio G. Pineda |

### Sprint 2 (Semana 2): Modelado de Persistencia, Repositorio y Autenticación Base
*Duración por alumno: 12 hs | Total Sprint: 36 hs*

| Tarea | Duración (HS) | Resultados Esperados | Responsable |
| :--- | :---: | :--- | :--- |
| **T2.1:** Configuración de repositorios GitHub bajo GitFlow y tableros Kanban en Jira. | 2 hs | Entornos colaborativos de versionado y gestión operativa listos. | Antonio G. Pineda |
| **T2.2:** Inicialización de proyecto Laravel 13.x y configuración de TailwindCSS. | 4 hs | Boilerplate base configurado con dependencias de frontend y backend. | Valeria Budiño |
| **T2.3:** Instalación y configuración de PostgreSQL con extensión espacial PostGIS. | 4 hs | Servidor de base de datos operativo con soporte para geometrías. | Enrique M. González |
| **T2.4:** Diseño del diagrama entidad-relación y migraciones de base de datos. | 4 hs | Esquema relacional con tablas de usuarios, pacientes, barrios y triage. | Enrique M. González |
| **T2.5:** Implementación de autenticación y autorización con roles (Laravel Breeze). | 4 hs | Sistema de login seguro con roles: Recepción, Médico y Dirección. | Valeria Budiño |
| **T2.6:** Pruebas unitarias de migraciones y modelos Eloquent con PostGIS. | 6 hs | Suite de tests automatizados de persistencia ejecutada sin errores. | Antonio G. Pineda |

### Sprint 3 (Semana 3): Módulo de Triage Clínico (Sistema Manchester), Clinical Override y Admisión
*Duración por alumno: 12 hs | Total Sprint: 36 hs*

| Tarea | Duración (HS) | Resultados Esperados | Responsable |
| :--- | :---: | :--- | :--- |
| **T3.1:** Maquetación del formulario reactivo de admisión en Livewire y TailwindCSS. | 4 hs | Pantalla de carga ágil de pacientes con validaciones en tiempo real. | Valeria Budiño |
| **T3.2:** Programación de la lógica del árbol de decisión clínico Manchester (MTS). | 4 hs | Algoritmo determinístico de clasificación por colores y tiempos. | Enrique M. González |
| **T3.3:** Mapeo de barrios de Formosa Capital en el formulario de admisión. | 4 hs | Selector georreferenciado normalizado con IDs de PostGIS. | Enrique M. González |
| **T3.4:** Emisión y visualización de ticket digital con color de prioridad asignado. | 4 hs | Vista resumen de ticket con código de color y tiempo de espera. | Valeria Budiño |
| **T3.5:** Componentes UX y modal de Clinical Override rápido con justificación diferida. | 4 hs | Interfaz ágil de 1 clic para reclasificar prioridad en emergencias. | Valeria Budiño |
| **T3.6:** Desarrollo de la tabla inmutable `triage_audit_logs` y lógica de reclasificación. | 4 hs | Bitácora de auditoría con registro de niveles, usuario, fecha y motivo. | Enrique M. González |
| **T3.7:** Pruebas de integración de clasificación clínica automatizada. | 6 hs | Reporte de cobertura y validación de casos críticos (Rojo/Naranja). | Antonio G. Pineda |
| **T3.8:** Testing de casos de discrepancia y reordenamiento de cola por override clínico. | 6 hs | Validación de trazabilidad de auditoría y respuesta en tiempo real. | Antonio G. Pineda |

### Sprint 4 (Semana 4): Cola de Atención Médica en Tiempo Real y Dashboard
*Duración por alumno: 12 hs | Total Sprint: 36 hs*

| Tarea | Duración (HS) | Resultados Esperados | Responsable |
| :--- | :---: | :--- | :--- |
| **T4.1:** Diseño y maquetación del panel médico con ordenamiento dinámico por MTS. | 4 hs | Dashboard médico interactivo y ergonómico. | Valeria Budiño |
| **T4.2:** Implementación de eventos y actualización reactiva de colas en Livewire. | 4 hs | Lista de espera actualizada al instante tras cada nuevo ingreso. | Antonio G. Pineda |
| **T4.3:** Lógica de cambio de estados del paciente (Llamado, En Consulta, Atendido). | 4 hs | Endpoints y métodos de control de flujo asistencial en Laravel. | Enrique M. González |
| **T4.4:** Formulario de registro de diagnóstico presuntivo y cierre de consulta. | 4 hs | Interfaz para seleccionar presunción diagnóstica (ej. dengue/gripe). | Valeria Budiño |
| **T4.5:** Optimización de consultas a la cola de espera mediante índices compuestos. | 3 hs | Consultas optimizadas con tiempos de respuesta menores a 50 ms. | Enrique M. González |
| **T4.6:** Testing de flujo completo de sala de espera desde admisión hasta alta médica. | 5 hs | Pruebas end-to-end simulando concurrencia de pacientes. | Antonio G. Pineda |

### Sprint 5 (Semana 5): Ingestión Meteorológica y Capa de Anonimización
*Duración por alumno: 12 hs | Total Sprint: 36 hs*

| Tarea | Duración (HS) | Resultados Esperados | Responsable |
| :--- | :---: | :--- | :--- |
| **T5.1:** Desarrollo del cliente HTTP para consumo de la API abierta Open-Meteo. | 4 hs | Servicio que ingesta lluvia acumulada y temperatura de Formosa. | Enrique M. González |
| **T5.2:** Implementación de caché y programación de tareas programadas (*Laravel Cron*). | 3 hs | Actualización diaria automática de clima sin redundancia de peticiones. | Enrique M. González |
| **T5.3:** Módulo de disociación y anonimización de datos clínicos (Ley N° 25.326). | 4 hs | Capa de servicio que exporta datos agregados sin identificadores. | Antonio G. Pineda |
| **T5.4:** Estructuración de microservicio FastAPI en Python para analítica. | 4 hs | Esqueleto del microservicio analítico con endpoints REST configurados. | Antonio G. Pineda |
| **T5.5:** Maquetación de vistas de configuración y parámetros epidemiológicos. | 4 hs | Panel administrativo para configurar umbrales de alerta y variables. | Valeria Budiño |
| **T5.6:** Verificación de seguridad y auditoría de protección de datos personales. | 3 hs | Informe de cumplimiento normativo de confidencialidad de datos. | Valeria Budiño |

### Sprint 6 (Semana 6): Motor Analítico de Alerta Temprana con Scikit-Learn
*Duración por alumno: 12 hs | Total Sprint: 36 hs*

| Tarea | Duración (HS) | Resultados Esperados | Responsable |
| :--- | :---: | :--- | :--- |
| **T6.1:** Procesamiento y limpieza de series temporales de consultas con Pandas. | 4 hs | Datasets procesados y agrupados por semana epidemiológica y barrio. | Antonio G. Pineda |
| **T6.2:** Modelado matemático del retardo temporal (*time-lag* de 7 a 14 días) lluvia-casos. | 3 hs | Función matemática de correlación de precipitaciones y eclosión. | Antonio G. Pineda |
| **T6.3:** Entrenamiento y ajuste del modelo de Machine Learning (Random Forest). | 5 hs | Modelo predictivo entrenado capaz de clasificar nivel de riesgo. | Antonio G. Pineda |
| **T6.4:** Desarrollo de endpoint en FastAPI para servir inferencias analíticas. | 4 hs | API interna que devuelve probabilidades de brote por barrio. | Enrique M. González |
| **T6.5:** Integración del retorno de alertas desde FastAPI hacia el core de Laravel. | 4 hs | Mecanismo de sincronización de alertas sanitarias en la base central. | Enrique M. González |
| **T6.6:** Diseño de interfaz para visualización de alertas epidemiológicas y métricas. | 4 hs | Componentes visuales (badges, banners y tablas de alertas tempranas). | Valeria Budiño |

### Sprint 7 (Semana 7): Visualización Geoespacial Barrial en Leaflet.js
*Duración por alumno: 12 hs | Total Sprint: 36 hs*

| Tarea | Duración (HS) | Resultados Esperados | Responsable |
| :--- | :---: | :--- | :--- |
| **T7.1:** Integración de la librería Leaflet.js sobre OpenStreetMap en el dashboard. | 3 hs | Mapa base interactivo centrado en las coordenadas de Formosa Capital. | Antonio G. Pineda |
| **T7.2:** Carga y renderizado de capas poligonales GeoJSON de barrios de la ciudad. | 4 hs | Mapa de coropletas coloreado dinámicamente según nivel de riesgo. | Antonio G. Pineda |
| **T7.3:** Implementación de capa de calor (*Heatmap*) basada en densidad de casos. | 3 hs | Representación continua de focos calientes de síndromes febriles. | Antonio G. Pineda |
| **T7.4:** Optimización de consultas espaciales en PostgreSQL usando funciones PostGIS. | 4 hs | Endpoint geoespacial de alta velocidad con agregaciones geográficas. | Enrique M. González |
| **T7.5:** Desarrollo de ventanas modales informativas al hacer clic en cada barrio. | 4 hs | Popups interactivos con detalle de consultas, clima y estado de alerta. | Valeria Budiño |
| **T7.6:** Pruebas de rendimiento del mapa interactivo y compatibilidad en navegadores. | 4 hs | Validación de renderizado fluido a 60 fps sin fugas de memoria. | Valeria Budiño |

### Sprint 8 (Semana 8): Pruebas Integrales (QA), Auditoría de Rendimiento y Documentación
*Duración por alumno: 11 hs | Total Sprint: 33 hs*

| Tarea | Duración (HS) | Resultados Esperados | Responsable |
| :--- | :---: | :--- | :--- |
| **T8.1:** Ejecución de pruebas integrales end-to-end de todos los módulos del sistema. | 4 hs | Matriz de casos de prueba ejecutada y corrección de bugs menores. | Antonio G. Pineda |
| **T8.2:** Auditoría de seguridad OWASP Top 10 y hardening de la aplicación Laravel. | 3 hs | Verificación de sanitización, políticas CORS y rate limiting. | Enrique M. González |
| **T8.3:** Evaluación de eficiencia energética y Green Software en el servidor. | 3 hs | Informe de consumo eficiente de cómputo y optimización de base de datos. | Enrique M. González |
| **T8.4:** Elaboración del Manual de Usuario y Guía de Operación para personal de CAPS. | 4 hs | Manual operativo ilustrado para mesa de entradas y profesionales. | Valeria Budiño |
| **T8.5:** Redacción del informe técnico final del TFI bajo normas APA. | 4 hs | Memoria técnica completa lista para presentación ante el tribunal. | Valeria Budiño |
| **T8.6:** Preparación del entorno de demostración en vivo y presentación para defensa. | 3 hs | Demo funcional estabilizada y guion de defensa técnica final. | Antonio G. Pineda |

---

### Resumen Consolidado de Horas por Alumno

| Alumno | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 | Sprint 5 | Sprint 6 | Sprint 7 | Sprint 8 | **TOTAL HS** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Budiño, Valeria** | 12 hs | 12 hs | 12 hs | 12 hs | 12 hs | 12 hs | 12 hs | 11 hs | **95 hs** |
| **González, Enrique M.** | 12 hs | 12 hs | 12 hs | 12 hs | 12 hs | 12 hs | 12 hs | 11 hs | **95 hs** |
| **Pineda, Antonio G.** | 12 hs | 12 hs | 12 hs | 12 hs | 12 hs | 12 hs | 12 hs | 11 hs | **95 hs** |
| **TOTAL EQUIPO** | **36 hs** | **36 hs** | **36 hs** | **36 hs** | **36 hs** | **36 hs** | **36 hs** | **33 hs** | **285 hs** |

---

## 7. BACKLOG DEL SPRINT (HISTORIAS DE USUARIO)

| ID | Título / Historia de Usuario | Prioridad | Estado | Tareas Técnicas | Criterios de Aceptación |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **HU01** | **Autenticación y Roles del Personal en Nodo Local**<br>*Como* integrante del equipo de salud del CAPS, *quiero* autenticarme en el servidor local del centro *para* acceder de forma ágil y segura a las herramientas correspondientes a mi rol operativo (Admisión, Triage MTS o Médico de Guardia). | Alta | To Do | - Configuración de Laravel Breeze en servidor local.<br>- Matriz de 4 roles y permisos RBAC.<br>- Middlewares de protección y ámbito de nodo. | - Inicio de sesión exitoso en red local redirige a la vista específica del rol.<br>- Funcionamiento 100% operativo sin requerir salida a internet pública.<br>- Bloqueo estricto de accesos no autorizados. |
| **HU02** | **Admisión y Clasificación de Triage**<br>*Como* enfermero/recepcionista de triage, *quiero* ingresar los síntomas y signos vitales del paciente *para* que el sistema determine automáticamente su prioridad Manchester. | Alta | To Do | - Componente Livewire de admisión.<br>- Algoritmo Manchester MTS.<br>- Generación de ticket con código de color. | - El sistema asigna obligatoriamente uno de los 5 colores estandarizados.<br>- Se registra barrio, edad y tiempo de evolución.<br>- El tiempo de respuesta es menor a 1 segundo. |
| **HU03** | **Gestión de Cola Médica en Tiempo Real**<br>*Como* médico de guardia, *quiero* visualizar la lista de espera ordenada por nivel de gravedad *para* llamar y atender prioritariamente a los casos más críticos. | Alta | To Do | - Vista reactiva de cola con Livewire.<br>- Ordenamiento por color MTS y hora de llegada.<br>- Acciones de cambio de estado. | - Los pacientes clasificados como Rojo o Naranja encabezan la lista siempre.<br>- La interfaz se actualiza automáticamente ante nuevos ingresos.<br>- El médico puede cambiar el estado a "En Consulta" con un clic. |
| **HU04** | **Registro Diagnóstico al Cierre de Consulta**<br>*Como* profesional médico, *quiero* registrar el diagnóstico presuntivo al finalizar la atención *para* alimentar las estadísticas epidemiológicas del centro. | Alta | To Do | - Formulario de cierre de consulta médica.<br>- Registro de patología presuntiva.<br>- Actualización de estado a "Atendido". | - Campo desplegable con diagnósticos frecuentes (Dengue, IRA, etc.).<br>- Validación obligatoria de diagnóstico antes de cerrar la consulta.<br>- El paciente sale de la cola de espera activa. |
| **HU05** | **Ingestión Meteorológica Automatizada**<br>*Como* sistema analítico, *quiero* obtener diariamente los datos de lluvia y temperatura de Formosa *para* correlacionarlos con las consultas sanitarias. | Media | To Do | - Comando programado en Laravel.<br>- Integración con API Open-Meteo.<br>- Persistencia en tabla meteorológica. | - Ingestión diaria sin fallos para las coordenadas -26.18, -58.17.<br>- Manejo de excepciones y caché ante caídas de conexión externa.<br>- Registro histórico de acumulados de lluvia. |
| **HU06** | **Telemetría Epidemiológica Asíncrona y Anonimización (Ley 25.326)**<br>*Como* oficial sanitario o desarrollador backend, *quiero* que los eventos de triage completados se disocien irreversiblemente y se sincronicen en segundo plano con la API central *para* nutrir el mapa epidemiológico provincial sin vulnerar la privacidad médica ni frenar la guardia ante cortes de red. | Alta | To Do | - Job asíncrono con Outbox Pattern en Laravel Queues.<br>- Filtro de disociación (conserva barrio, grupo etario y MTS; descarta DNI/nombres).<br>- Endpoint de ingesta `POST /api/v1/telemetry` en FastAPI con `X-CAPS-Key`. | - La telemetría no transmite datos personales identificables bajo ninguna circunstancia.<br>- Si no hay internet, los eventos se encolan localmente y se reintentan automáticamente al volver la conexión.<br>- Validación estricta con Pydantic y autenticación de nodo emisor por clave API. |
| **HU07** | **Predicción de Riesgo de Brote Epidemiológico**<br>*Como* epidemiólogo o director del CAPS, *quiero* que el modelo de IA evalúe las tendencias de casos febriles y clima *para* emitir alertas tempranas de brote. | Alta | To Do | - Pipeline de Scikit-Learn en FastAPI.<br>- Algoritmo de correlación con desfase temporal.<br>- Cálculo de umbral de alerta por barrio. | - Disparo de alerta temprana si se cumplen las condiciones de vector/casos.<br>- Clasificación del riesgo barrial en Bajo, Moderado o Alto.<br>- Tiempo de inferencia inferior a 500 ms. |
| **HU08** | **Mapa Interactivo de Calor por Barrios**<br>*Como* autoridad sanitaria, *quiero* visualizar un mapa de Formosa Capital con la concentración barrial de casos *para* coordinar operativos preventivos en territorio. | Alta | To Do | - Integración de Leaflet.js con OpenStreetMap.<br>- Procesamiento espacial con PostGIS.<br>- Capa de calor y popups barriales informativos. | - Representación vectorial precisa de los barrios de Formosa Capital.<br>- Coloreado dinámico según severidad de alerta.<br>- Interacción fluida al hacer zoom y clic en cada polígono. |
| **HU09** | **Reclasificación Manual y Auditoría Clínica (Clinical Override)**<br>*Como* personal de salud o médico de guardia, *quiero* ajustar manualmente el nivel de prioridad sugerido por el sistema con opciones de justificación rápida o diferida *para* hacer prevalecer el juicio clínico inmediato en situaciones críticas sin demorar la atención médica. | Alta | To Do | - Componente UX de cambio de prioridad de 1 clic.<br>- Modal de justificación con motivos predefinidos y opción diferida.<br>- Tabla de auditoría `triage_audit_logs`.<br>- Evento reactivo de reordenamiento de cola. | - El personal autorizado puede modificar la categoría MTS en cualquier momento.<br>- En emergencias críticas se permite guardar con 'Justificación Diferida' en 1 clic.<br>- Registro inmutable de nivel original, nivel final, usuario, fecha y motivo.<br>- La cola médica reordena al paciente de inmediato según el nuevo nivel. |

---

## 8. PLAN DE GESTIÓN Y ORGANIZACIÓN DEL PROYECTO

### 8.1. Metodología de Gestión Ágil con Jira Software
El seguimiento operativo del proyecto se implementa bajo el marco metodológico **Kanban**:
- **Tablero General del Proyecto:** Visualiza el flujo de valor global en columnas estándar (*Backlog*, *En Análisis*, *En Desarrollo*, *En Revisión/QA*, *Completado*). Permite el control del progreso conjunto del equipo y la sincronización entre sprints.
- **Tableros Kanban Individuales:** Se configuran vistas y tableros filtrados por asignación (`assignee`) para cada integrante (Valeria Budiño, Enrique González y Gabriel Pineda), garantizando el seguimiento de las horas y tareas comprometidas individualmente.
- **Métricas de Control:** Uso de diagramas de flujo acumulado (*Cumulative Flow Diagram*) y tiempos de ciclo (*Cycle Time*) para detectar cuellos de botella de forma temprana.

### 8.2. Control de Versiones y Gestión del Código con GitHub
- **Estrategia de Ramas (GitFlow Simplificado):**
  - Rama `main`: Contiene el código en estado de producción y versiones entregables etiquetadas (*Tags/Releases*).
  - Rama `develop`: Rama troncal de integración donde convergen los desarrollos semanales.
  - Ramas de características (`feature/HUxx-descripcion`): Ramas aisladas creadas para cada tarea o historia de usuario, fusionadas mediante *Pull Requests* con revisión obligatoria entre pares.
- **Registro de Incidencias (GitHub Issues):** Cada error, bug o mejora técnica detectada durante los sprints se documenta y etiqueta formalmente en GitHub, vinculándola con los commits asociados para auditoría técnica.

### 8.3. Diagrama de PERT (Red de Dependencias Lógicas)

![Figura 2: Diagrama de PERT – Red de Dependencias Lógicas y Camino Crítico](assets/diagrama_pert.png)

```mermaid
graph LR
    S1["Sprint 1: Relevamiento y Arquitectura"] --> S2["Sprint 2: BD PostGIS y Autenticación"]
    S2 --> S3["Sprint 3: Módulo de Triage MTS"]
    S2 --> S5["Sprint 5: Ingestión Meteorológica y Anonimización"]
    S3 --> S4["Sprint 4: Cola Médica en Tiempo Real"]
    S4 --> S6["Sprint 6: Motor Analítico con Scikit-Learn"]
    S5 --> S6
    S2 --> S7["Sprint 7: Mapas Geoespaciales Leaflet"]
    S6 --> S7
    S4 --> S8["Sprint 8: Testing QA y Documentación"]
    S7 --> S8
```

*Camino Crítico del Proyecto:* Sprint 1 ➔ Sprint 2 ➔ Sprint 3 ➔ Sprint 4 ➔ Sprint 6 ➔ Sprint 7 ➔ Sprint 8.

### 8.4. Diagrama de Gantt (Cronograma Semanal de Ejecución)

![Figura 3: Diagrama de Gantt – Cronograma Semanal de 8 Sprints](assets/diagrama_gantt.png)

```mermaid
gantt
    title Cronograma de Ejecución del TFI (8 Sprints Semanales)
    dateFormat  YYYY-MM-DD
    section Fase 1: Fundamentos
    Sprint 1 - Relevamiento y Arquitectura           :s1, 2026-10-13, 7d
    Sprint 2 - PostgreSQL PostGIS y Autenticación    :s2, after s1, 7d
    section Fase 2: Core Operativo
    Sprint 3 - Triage Clínico Manchester (MTS)       :s3, after s2, 7d
    Sprint 4 - Cola Médica en Tiempo Real            :s4, after s3, 7d
    section Fase 3: Analítica y Geoespacial
    Sprint 5 - Clima Open-Meteo y Anonimización      :s5, after s4, 7d
    Sprint 6 - Motor Predictivo con Scikit-Learn     :s6, after s5, 7d
    Sprint 7 - Mapas Leaflet y GeoJSON Barrios       :s7, after s6, 7d
    section Fase 4: Cierre y Calidad
    Sprint 8 - Testing QA, Green Software y Memoria  :s8, after s7, 7d
```

---

## 9. ÁREAS DE CONOCIMIENTO QUE INVOLUCRA

### 9.1. Asignaturas de la Carrera Aplicadas al Proyecto

| Asignatura TUP | Temas Involucrados | Tarea del Proyecto en la que se Aplica |
| :--- | :--- | :--- |
| **Programación IV** | Framework Laravel 13.x, arquitectura MVC/Servicios, autenticación y autorización con roles (Breeze), seguridad web, consumo de APIs REST y WebSockets. | Desarrollo del backend core, API de comunicación interna, gestión de colas de triage en tiempo real y seguridad global del sistema. |
| **Introducción al Análisis de Datos** | Tratamiento y preparación de datos con Python, Pandas, NumPy, detección de anomalías y modelado predictivo con Scikit-Learn. | Construcción del motor epidemiológico que procesa consultas y predice riesgos de brotes en función del clima. |
| **Base de Datos II & I** | Modelado relacional, diagramas entidad-relación, normalización estricta, índices compuestos, optimización de consultas SQL y transacciones ACID. | Diseño del esquema relacional en PostgreSQL para pacientes, historias clínicas mínimas, turnos y logs de auditoría. |
| **Metodología de Sistemas II & I** | Ciclos de vida de desarrollo de software, especificación formal de requerimientos funcionales y no funcionales, casos de uso, historias de usuario y diagramas UML. | Elaboración de la documentación de requerimientos, definición de criterios de aceptación (*DoD*) y modelado de procesos clínicos. |
| **Gestión de Desarrollo de Software** | Metodologías ágiles (Kanban/Scrum), tableros Jira, estimación de esfuerzo en horas, integración continua y control de versiones con Git/GitHub. | Planificación del cronograma en 8 Sprints semanales, trazabilidad de incidencias y administración del flujo de trabajo del equipo. |
| **Probabilidad y Estadística** | Análisis exploratorio de datos, series temporales, correlaciones bivariadas, distribuciones estadísticas y cálculo de desfases temporales (*time-lags*). | Modelado de la ventana de tiempo de 7 a 14 días entre lluvias intensas y la manifestación clínica de casos de dengue. |
| **Legislación** | Marco regulatorio informático, secreto profesional médico, Ley Nacional N° 25.326 de Protección de Datos Personales (Habeas Data) y derechos del paciente. | Diseño de la arquitectura de anonimización por capas para garantizar que los datos analíticos no expongan la identidad ciudadana. |
| **Programación III** | Arquitectura cliente-servidor, desarrollo web responsivo (*Mobile-First*), maquetación con componentes dinámicos y buenas prácticas de codificación. | Desarrollo de la interfaz de usuario en Blade/Livewire y estilos TailwindCSS para pantallas de admisión y consultorios. |
| **Inglés Técnico II & I** | Lectura y comprensión de documentación técnica avanzada, manuales de referencia de librerías y estándares internacionales de APIs. | Investigación e implementación de documentación oficial en inglés de Laravel 13.x, PostGIS, Scikit-Learn y Open-Meteo. |

### 9.2. Nuevos Conocimientos a Investigar

| Temas de Investigación | Tarea del Proyecto en la que se Aplicará | Bibliografía y Fuentes Consultadas (Normas APA) |
| :--- | :--- | :--- |
| **Sistema Manchester de Triage (MTS), Clinical Override y CDSS** | Diseño e implementación del algoritmo de clasificación de 5 niveles y mecanismo de reclasificación clínica manual en la sala de espera de los CAPS. | Mackway-Jones, K., Marsden, J., & Windle, J. (2014). *Emergency Triage: Manchester Triage Group* (3rd ed.). BMJ Books / John Wiley & Sons. |
| **Extensiones Geoespaciales con PostGIS y Consultas Espaciales** | Persistencia de polígonos barriales de Formosa y consultas espaciales de densidad de casos. | Obe, R. O., & Hsu, L. S. (2021). *PostGIS in Action* (3rd ed.). Manning Publications. |
| **Machine Learning para Series Temporales Epidemiológicas** | Entrenamiento del clasificador predictivo de brotes con Scikit-Learn en Python. | Géron, A. (2022). *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* (3rd ed.). O'Reilly Media. |
| **APIs Meteorológicas y Modelado de Clima Abierto** | Integración del consumo de datos meteorológicos de lluvia y temperatura de Formosa Capital. | Open-Meteo. (2024). *Open-Meteo Weather API Documentation: Historical and Forecast Weather Data*. https://open-meteo.com/en/docs |
| **Software Sustentable y Eficiencia Computacional (Green Software)** | Optimización del consumo de CPU y bases de datos para reducción de huella de carbono digital. | Green Software Foundation. (2023). *Software Carbon Intensity (SCI) Specification v1.0*. https://greensoftware.foundation/ |
| **Protección de Datos Personales en Sistemas de Salud** | Diseño de la capa de disociación y anonimización de historias clínicas. | Congreso de la Nación Argentina. (2000). *Ley Nacional N° 25.326 de Protección de los Datos Personales*. Boletín Oficial de la República Argentina. |

---

## 10. APORTES QUE SE ESPERA REALIZAR CON ESTE TRABAJO

### Aporte Individual – Valeria Budiño
> *“A nivel profesional, este proyecto me permite consolidar competencias avanzadas en el diseño de experiencias de usuario (UX) aplicadas al ámbito de la salud pública, donde la claridad, la velocidad y la accesibilidad de las interfaces son determinantes para el trabajo bajo presión del personal de enfermería. Para la comunidad de Formosa, representa una contribución tangible al desarrollo de herramientas que disminuyen el estrés en las salas de espera, garantizando un trato más ordenado, transparente y equitativo para los vecinos que asisten a los centros barriales.”*

### Aporte Individual – Enrique Maximiliano González
> *“En mi formación como programador, el desarrollo de la arquitectura de datos relacional y geoespacial con PostgreSQL y PostGIS, sumado al desarrollo de servicios backend en Laravel 13.x, constituye una experiencia de alta complejidad técnica que integra estándares profesionales de seguridad y rendimiento. Para el sistema sanitario local, el proyecto aporta una solución de software modular y de código abierto que demuestra cómo la tecnología puede optimizar recursos públicos sin generar dependencia de licencias comerciales de software privativo.”*

### Aporte Individual – Antonio Gabriel Pineda
> *“Desde el rol Full Stack y analítico, este trabajo integra disciplinas clave de la carrera: la programación reactiva de dashboards en tiempo real, la visualización geoespacial con Leaflet y la aplicación práctica de Inteligencia Artificial para la predicción de brotes de dengue, una problemática que golpea fuertemente a nuestra provincia año tras año. Aportar a la comunidad una herramienta preventiva que ayuda a las autoridades a anticiparse a un brote antes de que colapsen los efectores de salud es la mayor motivación técnica y social de este trabajo final.”*

---

## 11. FORMALIZACIÓN Y FIRMAS

### Conformidad de los Integrantes del Equipo

<br>

--------------------------------------------------  
**Budiño, Valeria**  
DNI Nº 39.939.318 – Legajo UTN Nº 3590  
Fecha de Presentación: 13 / 10 / 2026  

<br>

--------------------------------------------------  
**González, Enrique Maximiliano**  
DNI Nº 45.902.505 – Legajo UTN Nº 30600  
Fecha de Presentación: 13 / 10 / 2026  

<br>

--------------------------------------------------  
**Pineda, Antonio Gabriel**  
DNI Nº 41.606.771 – Legajo UTN Nº 30615  
Fecha de Presentación: 13 / 10 / 2026  

<br>

---

### Aceptación del Trabajo Final Integrador

<br>

--------------------------------------------------  
**Equipo Docente / Cátedra de Trabajo Final Integrador**  
Universidad Tecnológica Nacional – Facultad Regional Resistencia  
Extensión Áulica Formosa Capital (IPP)  

**Fecha de Aceptación:** \_\_\_\_ / \_\_\_\_ / 2026  
