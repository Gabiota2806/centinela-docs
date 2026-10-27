# 👥 Cuestionario de Decisiones: Roles, Jerarquía y Arquitectura Multi-Inquilino (TIF)
**Tecnicatura Universitaria en Programación – UTN FRRe (Extensión Áulica Formosa / IPP)**  
**Cátedra:** Trabajo Final Integrador  
**Docentes:** Mg. Federico Horacio Britez – Lic. Eduardo Roig  
**Equipo:** Valeria Budiño | Enrique Maximiliano González | Antonio Gabriel Pineda  
**Proyecto:** *Sistema de Gestión de Triage Digital y Alerta Temprana Epidemiológica para Centros de Atención Primaria de la Salud (CAPS)*  
**Fecha de elaboración:** 22 de Septiembre de 2026  

---

## 📌 1. Fundamentación: ¿Por qué es crucial definir esto ahora?

Durante la defensa del Plan de Trabajo y el coloquio final, los docentes de la cátedra (**Lic. Eduardo Roig** en Metodología y **Mg. Federico Britez** en Arquitectura/Backend) suelen evaluar con rigurosidad dos aspectos estructurales:

1. **El modelo de inquilinos (Tenancy Scope):**  
   *¿Dónde se despliega el software? ¿Es un sistema aislado para una sola salita que no se comunica con nadie, o es una plataforma en red pensada para articular la salud pública de Formosa?*
2. **El control de acceso basado en roles (RBAC) y la privacidad médica (Ley 25.326):**  
   *¿Puede el médico de un CAPS ver las historias de otro CAPS? ¿Quién tiene acceso a la identidad del paciente y quién solo ve métricas numéricas y mapas de calor? ¿Qué ve un funcionario ministerial frente a lo que ve un enfermero en la guardia?*

Dejar esto formalizado en el **Plan de Trabajo** (en Requerimientos, Arquitectura e Historias de Usuario) blinda el proyecto ante el tribunal docente, demostrando madurez arquitectónica y visión real de producto sanitario sin sobrecargar innecesariamente el cómputo de 95 hs por alumno.

---

## 📋 2. Ejes de Decisión para la Discusión Grupal

> **Instrucciones para el equipo:**  
> Analicen cada eje en conjunto. Cada opción cuenta con su análisis técnico, pros, contras y recomendación. Marquen con una `[X]` la opción elegida o anoten los acuerdos en el apartado de notas al pie de cada pregunta.

---

### Eje 1: Modelo de Despliegue e Inquilinos (Multi-tenant vs. Monocentro)
*Responsables de referencia:* **Enrique M. González** (Backend & Arquitectura) / **Gabriel Pineda** (Full Stack)

**Pregunta 1.1: ¿Cómo debe estructurarse el alcance institucional del sistema?**

- [ ] **Opción A: Multi-tenant Lógico Centralizado (Single Database con discriminador `caps_id`).**  
  - *Cómo funciona:* La aplicación se despliega en una única base de datos PostgreSQL. Las tablas operativas (`turnos`, `triages`, `atenciones`) tienen una columna `caps_id`. Laravel aísla automáticamente las consultas mediante *Global Scopes* para el personal operativo, mientras que el nivel directivo/ministerial tiene acceso transversal para supervisar la red completa y ver el mapa de calor epidemiológico de Formosa.  
  - *Ventajas:*  
    - Justifica plenamente la existencia del **Mapa de Alerta Temprana**: un brote de dengue es un fenómeno de ciudad, no de una sola salita. El Ministerio necesita ver datos consolidados de toda la red de CAPS.  
    - Arquitectura sumamente valorada por la cátedra sin la complejidad técnica de manejar múltiples bases de datos.  
    - Facilita la carga de datos de prueba (Seeders) simulando 2 o 3 CAPS de Formosa (ej.: CAPS San Antonio, CAPS San Agustín, Hospital Distrital 8).  
  - *Desafío:* Requiere aplicar correctamente el filtro de `caps_id` en las consultas de Laravel para que los centros no mezclen sus salas de espera.

- [ ] **Opción B: Piloto Monocentro (Single-tenant estricto para un solo CAPS).**  
  - *Cómo funciona:* El sistema se diseña exclusivamente para un centro de salud específico (ej.: solo CAPS San Antonio). No existe el concepto de "red de salitas" ni rol ministerial.  
  - *Ventajas:* Simplifica el modelo relacional inicial (no hay tabla de CAPS ni filtrado multi-inquilino).  
  - *Desventajas / Riesgo ante la cátedra:* Debilita el impacto del módulo epidemiológico de Python y Leaflet. Un mapa de calor de toda la ciudad de Formosa pierde fuerza si solo se alimenta de los pacientes que asisten a un único centro barrial.

- [X] **Opción C (Seleccionada y Optimizada): Arquitectura Distribuida "Edge-to-Hub" (Nodos Periféricos On-Premise + Hub Epidemiológico Central vía API REST).**  
  - *Cómo funciona:* Cada CAPS cuenta con un servidor físico local en su red interna (LAN) ejecutando Laravel 13 y PostgreSQL 16 local. El personal atiende y triaga pacientes con total operatividad *offline* (sin depender de internet). Los datos personales (DNI, nombres, historias clínicas) quedan resguardados localmente. Al registrarse un triage, una cola asíncrona (*Laravel Queue / Outbox Pattern*) envía un lote de telemetría disociada y anonimizada a la API de FastAPI en el servidor central mediante HTTPS con autenticación por `X-CAPS-Key`. Si se corta la conexión, los eventos se acumulan localmente y se reintentan automáticamente al restablecerse la red.  
  - *Ventajas:*  
    - **Operatividad Sanitaria Continua (Offline-First):** Ningún corte de internet detiene la guardia ni la sala de espera.  
    - **Cumplimiento Nativo de la Ley N° 25.326 (*Privacy by Design*):** Los datos identificatorios del paciente físicamente nunca salen a internet.  
    - **Desacoplamiento Tecnológico:** Laravel resuelve la gestión clínica local y FastAPI procesa la analítica y machine learning a escala ciudad.  

*Acuerdo del equipo / Notas:*  
**Decisión unánime del grupo (Sesión 4 - 22/09/2026):**  
Se adopta la Arquitectura Distribuida Edge-to-Hub.  
1. **Nodo Local CAPS:** Servidor físico on-premise con Laravel 13 + Livewire 3 + Alpine.js + PostgreSQL 16 local.  
2. **Sincronización:** Cola asíncrona en Laravel (Outbox Pattern) con reintentos automáticos tras cortes de red.  
3. **Seguridad e Ingesta:** Endpoint `POST /api/v1/telemetry` en FastAPI (Python 3.12) validado con Pydantic y autenticado mediante API Key fija en cabecera (`X-CAPS-Key`) por cada centro.  
4. **Base Central:** PostgreSQL 16 + PostGIS para la capa geoespacial y cruce con polígonos barriales de Formosa.

---

### Eje 2: Jerarquía y Catálogo de Roles de Usuario (RBAC)
*Responsables de referencia:* **Valeria Budiño** (UX/UI y Flujos) / **Gabriel Pineda** (Full Stack & Dashboard)

**Pregunta 2.1: ¿Qué roles de usuario formarán parte del sistema en Laravel Breeze?**

- [X] **Opción A (Seleccionada): Jerarquía de 4 Roles Especializados (3 Operativos Locales en CAPS + 1 Nivel Central Ministerial).**  
  1. **Personal de Mesa de Entrada / Admisión (Local CAPS):**  
     - Carga los datos de filiación del paciente (DNI, Nombre, Edad, Barrio de residencia, Contacto) y el motivo de consulta preliminar. Pasa el paciente a la cola de triage.  
  2. **Enfermería de Triage (Local CAPS):**  
     - Aplica el protocolo Manchester (toma de signos vitales, preguntas guía). El sistema calcula el color MTS. Cuenta con permiso para aplicar **Clinical Override** (reclasificación manual justificada).  
  3. **Profesional Médico de Guardia / Consultorio (Local CAPS):**  
     - Visualiza la sala de espera ordenada por prioridad clínica (Rojo -> Naranja -> Amarillo -> Verde -> Azul). Llama turnos, ingresa al paciente al consultorio, registra diagnóstico presuntivo y cierra la atención.  
  4. **Nivel Central / Autoridad Sanitaria y Epidemiológica (Ministerio / Dirección de Epidemiología):**  
     - Rol superior y transversal. **No accede a nombres ni DNI de pacientes** (cumpliendo con Ley 25.326), pero tiene acceso al **Mapa de Calor de Formosa Capital**, al panel de **Alertas Predictivas de Brotes (FastAPI + Open-Meteo)** y a métricas de carga comparativas entre los distintos CAPS.  

- [ ] **Opción B: Jerarquía Simplificada de 3 Roles (Fusión de Admisión y Triage).**  
  1. *Personal de Triage / Recepción* (un solo rol que hace el ingreso administrativo y la toma de signos vitales).  
  2. *Médico de Guardia*.  
  3. *Director Sanitario / Epidemiología* (mezcla la supervisión del CAPS con la analítica ministerial).  
  - *Ventaja:* Menos vistas en el prototipo inicial.  
  - *Desventaja:* Menos realista para centros de salud medianos donde la ventanilla de entrada está separada del box de enfermería.

- [ ] **Opción C: Jerarquía Extendida de 5 Roles (Sumando Administrador del Sistema).**  
  - Igual a la Opción A, pero separando explícitamente el rol de *Administrador Técnico* (que gestiona altas de usuarios, efectores y parámetros del sistema) del rol de *Autoridad Sanitaria/Epidemiólogo* (que consume los tableros clínicos y mapas de calor).

*Acuerdo del equipo / Notas:*  
**Decisión unánime del grupo (Sesión 4 - 22/09/2026):**  
Se aprueba el esquema de 4 roles. Además, se consensuó un **Panel Híbrido de Visualización**: mientras que el rol Ministerial tiene acceso al mapa global y control analítico integral en el servidor central, el personal de salud de cada CAPS (médicos/enfermeros) podrá consultar desde su interfaz local un mapa en modo lectura con las alertas de su área programática o barrio cuando exista conexión a internet.

---

### Eje 3: Aislamiento de Datos y Seguridad Sanitaria (Ley N° 25.326)
*Responsables de referencia:* **Enrique M. González** (Data & Seguridad) / Todo el equipo

**Pregunta 3.1: ¿Cómo debe comportarse el aislamiento de información entre distintos centros de salud?**

- [X] **Opción A (Seleccionada): Aislamiento Físico Operativo por CAPS + Telemetría Disociada (Privacy by Design).**  
  - Los usuarios con roles operativos (*Admisión, Enfermería, Médico*) solo pueden ver las colas y los pacientes de su propio CAPS asignado en su red local.  
  - Cada CAPS almacena los datos de sus pacientes en su propio servidor local PostgreSQL 16. Ningún dato filiatorio identificable sale a internet.  
  - La telemetría que viaja a FastAPI contiene únicamente datos disociados: `caps_id`, `barrio_nombre` (oficial de Formosa), `grupo_etario` (ej: 20-29), `triage_color`, `discriminador_mts`, temperatura y timestamp.  
  - Cumplimiento riguroso de la Ley N° 25.326 de Protección de Datos Personales y secreto médico.  

- [ ] **Opción B: Visibilidad Transversal Abierta entre CAPS.**  
  - Cualquier profesional médico puede ver la cola y los datos de cualquier CAPS de la ciudad.  
  - *Riesgo:* Crítica segura del tribunal docente por vulnerar la privacidad médica y el principio de mínimo privilegio en sistemas hospitalarios.

*Acuerdo del equipo / Notas:*  
**Decisión unánime del grupo (Sesión 4 - 22/09/2026):**  
Se establece el contrato de datos del payload JSON de telemetría sin incluir jamás DNI, nombres, teléfono ni direcciones exactas (únicamente barrio y grupo etario).

---

### Eje 4: Criterio Territorial para el Motor Epidemiológico
*Responsables de referencia:* **Gabriel Pineda** (Analítica Geoespacial) / **Enrique M. González** (APIs)

**Pregunta 4.1: Para alimentar el mapa de calor barrial de Formosa y las alertas tempranas, ¿qué localización geográfica debe prevalecer?**

- [X] **Opción A (Seleccionada): Barrio de Residencia Habitual del Paciente.**  
  - *Por qué:* En el caso de enfermedades de transmisión vectorial (como el dengue), el vector (*Aedes aegypti*) se cría y reproduce en el domicilio o peridomicilio del paciente. Si un vecino del *Barrio Eva Perón* (Circuito Cinco) se atiende de urgencia en el *Hospital Distrital 8* o en un CAPS céntrico, el foco epidemiológico que debe alertar el sistema es el **Barrio Eva Perón**.  
  - *Implementación:* El formulario de admisión solicita obligatoriamente el barrio de residencia (seleccionado de un listado cerrado con los barrios de Formosa Capital vinculados al GeoJSON).

- [ ] **Opción B: Ubicación del CAPS donde se realizó la consulta.**  
  - *Riesgo:* Distorsiona la realidad epidemiológica. Todos los casos se acumularían en el barrio donde está físicamente el edificio del CAPS, generando falsos positivos en zonas con hospitales grandes y dejando desprotegidos a los barrios donde realmente viven los pacientes.

*Acuerdo del equipo / Notas:*  
**Decisión unánime del grupo (Sesión 4 - 22/09/2026):**  
Se confirma el criterio de Barrio de Residencia. La carga en Mesa de Entrada validará la pertenencia a los barrios oficiales del GeoJSON provincial.

---

### Eje 5: Impacto en el Plan de Trabajo Formal (`Plan_de_Trabajo_TIF.md`)
*Responsables:* Todo el equipo

**Pregunta 5.1: Una vez acordados los puntos anteriores, ¿dónde y cómo actualizaremos el Plan de Trabajo para que quede formalmente blindado?**

- [X] **Estrategia Acordada:**  
  1. **Actualizar el Requerimiento RF01:** Formalizar la arquitectura distribuida por nodo CAPS y la matriz de 4 roles (Admisión, Triage MTS, Médico y Autoridad Sanitaria/Ministerio).  
  2. **Reforzar el Requerimiento RNF01 (Seguridad y Privacidad):** Dejar constancia formal del aislamiento físico perimetral en cada CAPS y la anonimización irreversible de la telemetría enviada a FastAPI (Ley 25.326).  
  3. **Ajustar el Diagrama de Arquitectura (Mermaid):** Reemplazar el diagrama monolítico por la arquitectura distribuida *Edge-to-Hub* (Nodos locales CAPS con PostgreSQL y Laravel Queues sincronizando vía HTTPS/API Key a FastAPI + PostGIS Central).  
  4. **Enriquecer la Historia de Usuario HU01 e interoperabilidad:** Criterio de aceptación para el funcionamiento *offline* local y sincronización asíncrona en segundo plano.  
  5. **Mantener inalteradas las 95 hs por alumno (285 hs):** La arquitectura Edge-to-Hub se implementa mediante componentes estándar (Laravel Queues y FastAPI REST endpoints), encajando con precisión en los Sprints 1, 2, 3 y 5 sin dilatar los plazos.  

*Acuerdo del equipo / Notas:*  
**Decisión unánime del grupo (Sesión 4 - 22/09/2026):**  
Aprobada la hoja de ruta de impacto. Una vez validado este cuestionario, se procederá a la actualización quirúrgica del Plan de Trabajo.

---

## 🚀 3. Conclusión y Pasos a Seguir

1. Compartir este cuestionario con Valeria y Maximiliano para su lectura y validación.
2. Registrar las respuestas acordadas en las casillas `[X]` y en las notas de cada eje.
3. Una vez consensuado, aplicaremos los cambios quirúrgicos en `Plan de Trabajo/Plan_de_Trabajo_TIF.md` y registraremos el hito en `ESTADO_DEL_PROYECTO.md`.
