# 🔄 Guía de Flujo de Trabajo y Sincronización entre Dispositivos
**Proyecto:** *Sistema de Gestión de Triage Digital y Alerta Temprana Epidemiológica (TIF)*  
**Dispositivos:** PC de Escritorio (Principal) ↔ Notebook (Reuniones / Cursado en IPP)

---

## 🎯 Objetivo de esta Guía
Explicar el procedimiento paso a paso para alternar el trabajo entre tu **PC de Escritorio** y tu **Notebook** garantizando que Antigravity siempre tenga el **100% del contexto, decisiones y avances** sin depender del historial local de chat de cada máquina.

---

## 🧠 ¿Cómo funciona el sistema de memoria?

Antigravity en cada computadora tiene su propio historial de chat local. Para que ambas máquinas compartan exactamente el mismo "cerebro", utilizamos dos archivos que viajan dentro de tu carpeta sincronizada:

| Archivo | Función | Comportamiento |
| :--- | :--- | :--- |
| **`AGENTS.md`** | **Reglas y Directivas del Workspace** | Antigravity lo lee **automáticamente** cada vez que inicias un chat en esta carpeta (en cualquier PC). Le dice quién eres, qué cátedra cursas y le exige consultar siempre la memoria viva. |
| **`ESTADO_DEL_PROYECTO.md`** | **Memoria Viva (Ledger de Estado)** | Es el cuaderno de bitácora donde se anotan las decisiones tomadas, tareas terminadas, estado de los sprints y próximos pasos. |

---

## 🚶‍♂️ Procedimiento Paso a Paso

### 1️⃣ Antes de salir de la PC de Escritorio (Paso a Notebook)
1. Antes de cerrar tu sesión de trabajo en el escritorio, escribe a Antigravity:
   > *"Cerramos la sesión en la de escritorio, actualicemos el estado del proyecto."*
2. Antigravity actualizará `ESTADO_DEL_PROYECTO.md` con las últimas decisiones y marcará la bitácora.
3. Asegúrate de que la sincronización de tu carpeta esté completa (si usas Git: `git add .`, `git commit -m "...", git push`; si usas sincronización en nube, espera a que termine de sincronizar).

---

### 2️⃣ Al abrir la Notebook (en la reunión o en el IPP)
1. Abre tu Notebook y verifica que la carpeta del proyecto esté actualizada (si usas Git: `git pull`).
2. Abre Antigravity y selecciona la carpeta del proyecto:
   `Documentos/TUP/Cuarto Cuatrimestre/TIF/Proyecto`
3. Inicia un nuevo chat y envía un mensaje corto como:
   > *"Hola, continúo desde la notebook. Leé el estado del proyecto y continuemos."*
4. **¿Qué sucede internamente?**
   - Antigravity detecta automáticamente `AGENTS.md`.
   - Lee `ESTADO_DEL_PROYECTO.md`.
   - Sabe de inmediato en qué punto exacto quedaron en la de escritorio, qué se aprobó y qué falta por hacer.

---

### 3️⃣ Antes de cerrar la Notebook (Paso a PC de Escritorio)
1. Al terminar la reunión con el equipo o la clase, escribe a Antigravity en la Notebook:
   > *"Terminamos la reunión/clase. Actualiza el estado del proyecto con lo acordado."*
2. Antigravity registrará las decisiones tomadas en `ESTADO_DEL_PROYECTO.md`.
3. Sincroniza la carpeta hacia la nube o sube los cambios a Git (`git push`).

---

### 4️⃣ Al regresar a la PC de Escritorio
1. Asegúrate de sincronizar la carpeta (si usas Git: `git pull`).
2. Abre un chat en la PC de escritorio y escribe:
   > *"Hola, retomamos el trabajo en la de escritorio. Leé el estado del proyecto."*
3. Antigravity cargará todo lo que definiste en la Notebook y continuarás programando sin ningún salto o pérdida de contexto.

---

## ❓ Preguntas Frecuentes y Solución de Dudas

### ¿Qué pasa si abro un chat en la Notebook y parece que no recuerda algo?
Simplemente dile:
> *"Revisá los archivos AGENTS.md y ESTADO_DEL_PROYECTO.md para ponerte en contexto."*  
Con esa sola instrucción leerá todos los antecedentes del proyecto.

### ¿Por qué no sincronizar la carpeta del sistema de Antigravity (`~/.gemini`) directamente?
Porque esa carpeta oculta guarda identificadores únicos de procesos, tokens locales de sesión y sockets del sistema operativo. Sincronizarla entre dos computadoras puede corromper los archivos locales o causar conflictos de lectura/escritura. El método de mantener la memoria en **`AGENTS.md` + `ESTADO_DEL_PROYECTO.md`** es el estándar limpio y seguro.

### ¿Qué hago si tomamos una decisión muy importante en papel o verbalmente en la reunión?
Abre `ESTADO_DEL_PROYECTO.md` directamente o dile a Antigravity:
> *"Anotemos en el estado del proyecto que en la reunión con el grupo acordamos la Opción X para el triage."*
