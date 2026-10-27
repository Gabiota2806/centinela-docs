# 🏛️ Justificación Arquitectónica: Modelado de Roles con Enums Nativos (PHP 8.3) y Principios SOLID
**Proyecto:** *Sistema de Gestión de Triage Digital y Alerta Temprana Epidemiológica (Centinela)*  
**Carrera:** Tecnicatura Universitaria en Programación (UTN FRRe – Extensión Áulica Formosa)  
**Cátedra:** Trabajo Final Integrador (TFI) | **Docentes:** Mg. Federico H. Britez – Lic. Eduardo Roig  
**Autores:** Antonio Gabriel Pineda, Valeria Budiño, Enrique Maximiliano González  
**Fecha:** Octubre de 2026 | **Versión:** 1.0.0  

---

## 1. El Dilema Arquitectónico: Enums y el Principio de Abierto/Cerrado (OCP)

Durante el diseño del control de acceso basado en roles (RBAC) para el nodo local de los Centros de Atención Primaria de la Salud (CAPS), se analizó la tensión teórica entre dos enfoques:
1. **Control de acceso dinámico en base de datos:** Paquetes como `spatie/laravel-permission` (tablas `roles`, `permissions`, `model_has_roles`).
2. **Modelado tipado en código:** `Backed Enums` nativos de PHP 8.3 (`UserRole: string`) integrados con *Gates* y *Policies* de Laravel.

### La Pregunta Teórica sobre SOLID:
> *¿El uso de un Enum viola el Principio de Abierto/Cerrado (OCP - Open/Closed Principle) al requerir la modificación de su código fuente cada vez que se agrega un nuevo rol?*

---

## 2. Fundamentación Técnica: Dominio Cerrado vs. Dominio Dinámico (DDD)

Desde la perspectiva del **Diseño Guiado por el Dominio (Domain-Driven Design - DDD)**, la validez del patrón depende de la naturaleza del modelo:

### A. Dominios Dinámicos (donde el Enum es un antipatrón):
En sistemas donde el cliente o administrador del sistema crea roles arbitrarios en tiempo de ejecución (ej. un CMS con roles como *"Editor Junior"* o *"Revisor Comercial"*), los roles son **datos mutables** y deben residir en la base de datos para no obligar a re-desplegar código.

### B. Dominios Finitos y Regulados (el caso sanitario de Centinela):
En la salud pública provincial y en el protocolo clínico Manchester (MTS), los roles **no son dinámicos ni configurables por el usuario final**. Están estrictamente regidos por:
* La **Ley Nacional N° 25.326** de Protección de Datos Personales (aislamiento de datos identificatorios).
* Las **incumbencias legales y títulos profesionales** (un personal administrativo jamás puede diagnosticar; un enfermero clasifica según discriminadores objetivos; el médico tiene la potestad de *Clinical Override*).
* La **normativa sanitaria del Ministerio de Desarrollo Humano de Formosa**.

Por lo tanto, los 4 roles del sistema (`Admision`, `Triage`, `Medico`, `Ministerio`) representan un **conjunto finito, cerrado y formalmente inmutable de tipos de dominio**. 

---

## 3. Desacoplamiento para el Cumplimiento Estricto de SOLID

Para que la adopción del Enum no degrade la arquitectura ni viole los principios SOLID, se implementó la siguiente estrategia de desacoplamiento:

### 1. Principio de Responsabilidad Única (SRP):
El `UserRole` tiene una **única responsabilidad**: garantizar la seguridad de tipos (*Type Safety*) y proveer etiquetas legibles en la interfaz. **No contiene lógica de autorización ni reglas clínicas**.

```php
namespace App\Enums;

enum UserRole: string
{
    case Admision = 'admision';
    case Triage = 'triage';
    case Medico = 'medico';
    case Ministerio = 'ministerio';

    public function label(): string
    {
        return match($this) {
            self::Admision => 'Personal de Admisión',
            self::Triage => 'Enfermería de Triage MTS',
            self::Medico => 'Profesional Médico de Guardia',
            self::Ministerio => 'Autoridad Sanitaria / Nivel Central',
        };
    }
}
```

### 2. Principio de Abierto/Cerrado (OCP) vía *Gates* y *Policies*:
Se prohíbe terminantemente la dispersión de condicionales en controladores o componentes Livewire (`if ($user->role === UserRole::Medico)`). La lógica de autorización se traslada a abstracciones de alto nivel (*Gates* y *Policies*):

```php
// En AppServiceProvider o TriagePolicy:
Gate::define('classify-triage', fn (User $user) => 
    in_array($user->role, [UserRole::Triage, UserRole::Medico])
);

Gate::define('clinical-override', fn (User $user) => 
    $user->role === UserRole::Medico
);
```

**Resultado:** Si en el futuro el Ministerio incorpora un nuevo rol regulado (ej. `UserRole::ResidenteMedico`), **los controladores y vistas permanecen cerrados a la modificación**; únicamente se actualiza la regla centralizada en la política de autorización, eliminando el riesgo de *Shotgun Surgery*.

---

## 4. Matriz Comparativa de Ingeniería y Green Software

| Dimensión Técnica | Enums Nativos (PHP 8.3) + Policies | Paquetes Dinámicos (`spatie/laravel-permission`) |
| :--- | :--- | :--- |
| **Seguridad de Tipos (Type Safety)** |  **Estricta en compilación/análisis estático.** Previene errores de tipeo y typos en runtime. | ⚠️ **Débil.** Se basa en cadenas de texto mágicas (`'medico'`). |
| **Consumo de Base de Datos** | ⚡ **0 consultas adicionales.** El rol se resuelve en el mismo registro del usuario. | 🐢 **2 a 3 consultas SQL con JOINs** por cada ciclo de vida de la petición (o dependencia de Redis). |
| **Arquitectura de Base de Datos** | **Esquema limpio y normalizado** (un solo campo `role` en la tabla `users`). | Agrega 5 tablas intermedias (`roles`, `permissions`, `model_has_roles`, etc.). |
| **Green Software / Eficiencia Energética** |  **Huella de carbono mínima.** Ejecución directa en memoria RAM; ideal para servidores locales en CAPS. | Mayor carga de I/O de disco y serialización de objetos. |
| **Resiliencia Offline** |  **Nativa.** Cero dependencia de servicios de caché externa para verificar permisos. | Requiere sincronización de caché de permisos ante caídas. |

---

## 5. Argumento de Defensa ante el Tribunal Evaluador

> *"Elegimos modelar los roles mediante Backed Enums nativos de PHP 8.3 porque en el dominio sanitario de atención primaria los roles no son configuraciones dinámicas de usuario, sino tipologías legales cerradas. Para satisfacer el Principio de Abierto/Cerrado (OCP) y de Responsabilidad Única (SRP), desacoplamos la identidad del rol de las reglas de autorización utilizando Policies y Gates de Laravel. Esta decisión elimina la sobrecarga innecesaria de 5 tablas relacionales y múltiples consultas SQL por petición, resultando en un software más robusto, estrictamente tipado y eficiente energéticamente en las terminales físicas de los CAPS."*
