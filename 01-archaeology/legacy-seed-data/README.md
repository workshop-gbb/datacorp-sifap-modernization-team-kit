# Conjunto de datos heredados sintéticos

> **Ruta:** [Kit del equipo](../../README.md) › [Etapa 1](../README.md) › **Conjunto de datos heredados sintéticos**

**Los registros procesados por el SIFAP heredado.** Esta carpeta contiene los mismos archivos de ancho fijo cargados en la instancia Adabas del laboratorio compartido para comparar el comportamiento heredado con el sistema moderno.

| Campo | Valor |
|---|---|
| **Público objetivo** | Pareja 4 (DBA + QA); la Pareja 3 consume los datos durante la migración |
| **Prerrequisitos** | Leer los DDM de [`legacy-sifap/adabas-ddms/`](../legacy-sifap/adabas-ddms/) |
| **Tiempo estimado** | 15 min |
| **Etapa** | Etapa 1: Arqueología; entrada para la Etapa 3 |
| **Resultado esperado** | Registros decodificados para validar el sistema moderno |

> [!IMPORTANT]
> **Datos 100 % sintéticos.** No contienen datos personales reales, ningún CPF o NIS asignado a una persona real ni registros de producción. Los dígitos de control son válidos únicamente para ejercitar los validadores heredados.

---

## Archivos y volúmenes

| Archivo | Registros | Bytes por registro (sin incluir el salto de línea) | Diseño de origen |
|---|---:|---:|---|
| `beneficiary.dat` | 500 | 1739 | `layout-beneficiary.txt`, archivo 150 BENEFICIARY |
| `payment.dat` | 2000 | 855 | `layout-payment.txt`, archivo 152 PAYMENT |
| `social-program.dat` | 6 | 361 | `layout-social-program.txt`, archivo 151 SOCIAL-PROGRAM |
| `audit.dat` | 200 | 4995 | `layout-audit.txt`, archivo 153 AUDIT |

---

## Regeneración

Ejecuta desde la raíz del repositorio:

```bash
python3 01-archaeology/legacy-seed-data/generate_seed.py
```

El generador utiliza únicamente la biblioteca estándar de Python 3 y una semilla fija, por lo que su salida es reproducible byte por byte. Este README es generado. Los traductores deben actualizar el texto dentro de `write_readme()`, no solo este archivo generado.

---

## Notas sobre el diseño

Hay un registro físico por línea. Los campos alfanuméricos son ASCII y se rellenan con espacios a la derecha. Los campos numéricos desempaquetados son dígitos rellenados con ceros a la izquierda.

> [!WARNING]
> Los campos decimales empaquetados son BCD binarios con la escala declarada en el DDM/FDT. **No se pueden leer como texto y requieren decodificación antes de cualquier carga en PostgreSQL.** Por la misma razón, convertir identificadores en números descarta los ceros iniciales de los valores CPF y NIS.

Los grupos periódicos y los campos MU se emiten con el número máximo de ocurrencias para que los scripts ADACMP/ADALOD carguen registros deterministas de ancho completo. El salto de línea no forma parte del ancho del registro.

---

## Datos preparados para el aprendizaje

- Los dígitos de control de CPF y NIS utilizan los algoritmos de módulo 11 de [`SUBVALCP.NSN`](../legacy-sifap/natural-programs/SUBVALCP.NSN) y [`SUBVALNI.NSN`](../legacy-sifap/natural-programs/SUBVALNI.NSN).
- Algunos beneficiarios tienen un CPF válido que comienza por `000` para la ruta de excepción de pruebas gubernamentales.
- Los valores de ingresos familiares atraviesan las bandas de cálculo de 300, 600, 1000 y 1500.
- Los beneficiarios de la región `99` ejercitan la rama de elegibilidad internacional o diplomática.
- Los dependientes cubren situaciones sin dependientes, con varios, inactivos y dados de baja, además de un registro con el máximo de 10 ocurrencias.
- Los pagos incluyen reversiones, conciliación divergente, devoluciones bancarias y filas con valores bruto, de descuento y neto deliberadamente desequilibrados para los laboratorios de informes.

---

### Continúa leyendo

| Anterior | Siguiente |
|---|---|
| [Etapa 1: Arqueología](../README.md)<br/><sub>Índice de la etapa y sus artefactos.</sub> | [DDM de Adabas](../legacy-sifap/adabas-ddms/README.md)<br/><sub>Definiciones de campos que describen estos registros.</sub> |

<sub>[Volver al índice del Kit del Equipo](../../README.md)</sub>
