# Plantilla de runbook del equipo

![Tipo: runbook](https://img.shields.io/badge/Type-Runbook-171717?style=flat-square)
![Responsable: DevOps](https://img.shields.io/badge/Owner-DevOps-737373?style=flat-square)

> **Ruta:** [Kit del equipo](../README.md) › [Documentación](README.md) › **Runbook**

**Plantilla para documentar cómo ejecutar, verificar y diagnosticar la solución de los participantes.**
Complétala con los comandos y la evidencia del equipo; no describe ni da acceso a los entornos del instructor.

| Campo | Valor |
|---|---|
| **Público objetivo** | Ingeniero DevOps y todo el equipo |
| **Prerrequisitos** | Configuración local completada según [`00-SETUP.md`](../00-SETUP.md) |
| **Resultado esperado** | Entorno local funcional, CI comprensible y solicitud de ayuda adecuada |

---

## Comprobaciones iniciales (primer uso)

- [ ] **Verifica los prerrequisitos** — ejecuta cada línea y confirma que no haya errores:

```bash
git --version
java -version
node --version
docker --version
specify version
```

> [!NOTE]
> El kit no incluye un prototipo listo. Cuando el equipo cree `backend/`, `frontend/` y, si es necesario, `infra/`, registra aquí los comandos reales de ejecución.

Después de crear el prototipo, documenta:

| Servicio | URL / Comando |
|---|---|
| Estado de salud del backend | — |
| Swagger UI | — |
| Frontend local | — |
| Cómo configurar la autenticación local, sin registrar contraseñas | — |

---

## Rutina diaria

- [ ] **Comprueba el estado del repositorio:**

```bash
git status
```

- [ ] **Ejecuta las pruebas del backend** (cuando exista `backend/`):

```bash
cd backend && ./mvnw test
```

- [ ] **Ejecuta las pruebas del frontend** (cuando exista `frontend/`):

```bash
cd frontend && pnpm test
```

---

## CI — Comprende los workflows

La CI se ejecuta automáticamente con los pushes a `main`, `develop`, `spec/**` e `impl/**`.

| Archivo de workflow | Qué verifica | Cuándo se ejecuta |
|---|---|---|
| `ci.yml` | `mvn verify` del backend, lint + pruebas + comprobación de tipos del frontend, fmt + validate de Terraform | En cada push y PR |
| `spec-quality.yml` | markdownlint y trazabilidad de REQ-ID | Cuando cambian archivos `.md` o `specs/` |

- [ ] **Cuando falle la CI** — abre la pestaña Actions de GitHub, selecciona la ejecución fallida y lee el log.
- [ ] **Corrige localmente** — reproduce el error con los comandos del prototipo creado por el equipo antes de volver a hacer push.

---

## Infraestructura creada por el equipo — Etapa 4

El kit no incluye recursos aprovisionados, archivos de estado ni una suscripción configurada.
Si el alcance incluye infraestructura, sigue la [guía de la Etapa 4](../04-evolution/GUIDE.md) y documenta solo lo que cree el equipo.

- [ ] Registra los módulos y archivos de configuración que existen.
- [ ] Registra los comandos de validación y el resultado de la revisión del plan.
- [ ] Confirma los permisos y límites antes de desplegar.
- [ ] Describe la autenticación sin versionar secretos, tokens ni archivos de estado.
- [ ] Si no se ha desplegado nada, declara esa limitación en lugar de presentar un entorno como listo.

---

## Problemas comunes

| Síntoma | Causa probable | Corrección | Cómo confirmarlo |
|---|---|---|---|
| El entorno local se bloquea | El puerto 5432, 8080 o 3000 ya está en uso | Ejecuta `lsof -i :5432` y detén el proceso | El servicio se inicia sin un error de puerto |
| `mvn verify` falla en Testcontainers | Docker no está en ejecución | Inicia Docker Desktop | Las pruebas se aprueban en la siguiente ejecución |
| `pnpm test` falla en las instantáneas | El componente se modificó intencionalmente | Ejecuta `pnpm test -- -u` para actualizar las instantáneas | Las pruebas se aprueban después de la actualización |
| Se rechaza el plan de infraestructura | La configuración no cumple los límites o las políticas autorizadas para el equipo | Lee el diagnóstico y revisa el plan antes de desplegar | El plan revisado supera las validaciones |
| GitHub Actions no puede acceder a Azure | La autenticación no corresponde al repositorio, la rama o el entorno del equipo | Comprueba la configuración OIDC autorizada y pide ayuda a quien gestione el acceso | El workflow se autentica sin secretos versionados |

---

## Cuándo pedir ayuda a la persona facilitadora

- [ ] El build lleva más de 20 minutos fallando sin solución.
- [ ] La suscripción de Azure parece estar suspendida.
- [ ] Se ejecutó por error una acción irreversible, como `terraform destroy`.

Usa el formato de solicitud de ayuda de tres líneas descrito en [`00-TEAM-FLOW.md §4`](../00-TEAM-FLOW.md).

---

### Sigue leyendo

| Anterior | Siguiente |
|---|---|
| [FAQ](FAQ.md)<br/><sub>Preguntas frecuentes.</sub> | [Solución de problemas](troubleshooting.md)<br/><sub>Errores comunes y soluciones.</sub> |

<sub>[Volver al índice del kit](README.md)</sub>
