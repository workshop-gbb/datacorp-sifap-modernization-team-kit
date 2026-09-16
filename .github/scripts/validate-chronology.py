#!/usr/bin/env python3
"""Valida que los documentos del kit concuerden con las cabeceras del SIFAP.

Por qué existe esta puerta
--------------------------
El corpus tiene dos capas. Los documentos de época sobre el SIFAP *pueden*
contradecir al código: la divergencia de la documentación es la lección de la
etapa 1, y cada divergencia deliberada está registrada en DECLARED-DRIFT.md.
Las guías del propio kit *no* pueden contradecir al código: una guía que
atribuye mal un programa envía a la pareja a la evidencia equivocada y rompe el
ejercicio que debería enseñar.

Este script convierte esa distinción en una puerta de compilación. Lee las
cabeceras `* AUTHOR:` y `* DATE:` directamente del corpus de solo lectura y
después contrasta con ellas las tablas de los documentos de verdad del kit.

Qué comprueba
-------------
1. Cada miembro Natural, JCL y DDM tiene cabecera AUTHOR y DATE analizable.
2. Las tablas canónicas de 01-archaeology/legacy-sifap/CHRONOLOGY.md coinciden
   exactamente con esas cabeceras (autoría y fecha completa de creación).
3. La tabla de asignación por pareja de natural-programs/README.md coincide con
   ellas (autoría y año de creación).
4. El intervalo del corpus afirmado en CHRONOLOGY.md es igual al intervalo real.
5. DECLARED-DRIFT.md tiene identificadores únicos y cita solo archivos existentes.

Restricciones de diseño
-----------------------
Python 3.11+, solo biblioteca estándar, para que la integración continua no
necesite `pip install`. Solo se comprueban las tablas situadas bajo un título
con nombre, lo que deja fuera de alcance la prosa y las tablas narrativas
derivadas por construcción.

Código de salida
----------------
Distinto de cero cuando hay cualquier error, con una anotación `::error` por hallazgo.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CORPUS = REPO_ROOT / "01-archaeology" / "legacy-sifap"
PROGRAMS = CORPUS / "natural-programs"
DDMS = CORPUS / "adabas-ddms"
CHRONOLOGY = CORPUS / "CHRONOLOGY.md"
DRIFT = CORPUS / "DECLARED-DRIFT.md"
PROGRAMS_README = PROGRAMS / "README.md"

MEMBER_SUFFIXES = (".NSP", ".NSN", ".NSC", ".NSA", ".NSL", ".jcl")

# Los miembros Natural usan `* AUTHOR:`; el JCL usa `//* AUTHOR...:`. Un solo
# patrón cubre ambos, porque todo lo anterior a la palabra clave es puntuación
# de comentario.
AUTHOR_RE = re.compile(
    r"^\s*(?://)?\*\s*AUTHOR\.*:\s*(.+?)\s*$", re.IGNORECASE)
DATE_RE = re.compile(
    r"^\s*(?://)?\*\s*DATE\.*:\s*(\d{2}/\d{2}/\d{4})\s*$", re.IGNORECASE)
HEADER_SCAN_LINES = 20

YEAR_RE = re.compile(r"\b(19[89]\d|20[0-2]\d)\b")
FULL_DATE_RE = re.compile(r"\b\d{2}/\d{2}/\d{4}\b")
DRIFT_ID_RE = re.compile(r"`(DRIFT-\d{2})`")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)#]+)(?:#[^)]*)?\)")

# La afirmación sobre el intervalo transcurrido es la única frase en prosa que
# lee esta puerta, así que necesita la redacción de la rama donde se ejecuta.
# Rutas, números de sección y datos de las tablas son idénticos en cada edición.
SPAN_PHRASE = {
    "en": "{n} calendar years",
    "pt-br": "{n} anos civis",
    "es": "{n} años naturales",
}


def branch_language() -> str:
    metadata = REPO_ROOT / ".github" / "language.json"
    if not metadata.is_file():
        return "en"
    try:
        return json.loads(metadata.read_text(encoding="utf-8")).get("language", "en")
    except json.JSONDecodeError:
        return "en"


class Reporter:
    """Reúne los hallazgos e imprime anotaciones de GitHub Actions."""

    def __init__(self) -> None:
        self.errors: list[str] = []

    def error(self, file: Path | str, message: str) -> None:
        rel = file if isinstance(
            file, str) else file.relative_to(REPO_ROOT).as_posix()
        self.errors.append(f"{rel}: {message}")
        print(f"::error file={rel}::{message}")


def normalize(text: str) -> str:
    """Normaliza mayúsculas, puntuación y espacios para comparar nombres."""
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def read_header(path: Path) -> tuple[str | None, str | None]:
    author = date = None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines()[:HEADER_SCAN_LINES]:
        if author is None and (match := AUTHOR_RE.match(line)):
            author = match.group(1)
        if date is None and (match := DATE_RE.match(line)):
            date = match.group(1)
    return author, date


def collect_corpus(reporter: Reporter) -> dict[str, tuple[str, str]]:
    """Asigna cada artefacto del corpus a su (autoría, dd/mm/aaaa) declarada."""
    canon: dict[str, tuple[str, str]] = {}
    sources = [p for p in sorted(PROGRAMS.iterdir())
               if p.suffix in MEMBER_SUFFIXES]
    sources += sorted(DDMS.glob("*.ddm"))
    for path in sources:
        author, date = read_header(path)
        if author is None or date is None:
            reporter.error(
                path, "la cabecera no tiene una línea '* AUTHOR:' o '* DATE:' analizable")
            continue
        canon[path.name] = (author, date)
    return canon


def table_under_heading(path: Path, heading_pattern: str) -> list[tuple[int, str]]:
    """Devuelve la primera tabla Markdown tras un título, como (línea, contenido)."""
    heading_re = re.compile(heading_pattern)
    lines = path.read_text(encoding="utf-8").splitlines()
    rows: list[tuple[int, str]] = []
    in_section = seen_table = False
    for index, line in enumerate(lines, start=1):
        if line.startswith("#"):
            if in_section and seen_table:
                break
            in_section = bool(heading_re.search(line))
            continue
        if not in_section:
            continue
        if line.lstrip().startswith("|"):
            seen_table = True
            rows.append((index, line))
        elif seen_table and line.strip():
            break
    return rows


def check_table(
    path: Path,
    heading_pattern: str,
    canon: dict[str, tuple[str, str]],
    reporter: Reporter,
    *,
    full_date: bool,
) -> int:
    """Comprueba que cada fila de artefacto coincida con las cabeceras."""
    checked = 0
    other_authors = {normalize(author) for author, _ in canon.values()}
    for line_no, row in table_under_heading(path, heading_pattern):
        cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
        if all(set(cell) <= set("-: ") for cell in cells):
            continue
        named = [name for name in canon if f"`{name}`" in row]
        if len(named) != 1:
            continue
        name = named[0]
        author, date = canon[name]
        haystack = normalize(row)
        location = f"{path.relative_to(REPO_ROOT).as_posix()}:{line_no}"

        if normalize(author) not in haystack:
            wrong = sorted(o for o in other_authors if o !=
                           normalize(author) and o in haystack)
            detail = f" (la fila cita '{wrong[0]}')" if wrong else ""
            reporter.error(
                location, f"{name} tiene autoría '{author}' en su cabecera{detail}")

        expected = date if full_date else date[-4:]
        found = FULL_DATE_RE.findall(
            row) if full_date else YEAR_RE.findall(row)
        if expected not in found:
            kind = "fecha de creación" if full_date else "año de creación"
            reporter.error(
                location, f"{name} tiene {kind} {expected} en su cabecera; la fila dice {found or 'nada'}")
        checked += 1
    return checked


def check_corpus_span(canon: dict[str, tuple[str, str]], reporter: Reporter) -> None:
    """El intervalo declarado debe ser igual al que el corpus cubre de verdad."""
    years = sorted(date[-4:] for _, date in canon.values())
    text = CHRONOLOGY.read_text(encoding="utf-8")
    section = text.split("## 2.")[1].split("## 3.")[
        0] if "## 2." in text else ""
    if years[0] not in section:
        reporter.error(
            CHRONOLOGY, f"la fuente fechada más antigua es {years[0]}, que la sección 2 no declara")
    elapsed = 2026 - int(years[0])
    template = SPAN_PHRASE.get(branch_language(), SPAN_PHRASE["en"])
    phrase = template.format(n=elapsed)
    if phrase not in section:
        reporter.error(
            CHRONOLOGY, f"el intervalo de {years[0]} al año de referencia 2026 es '{phrase}'")


def check_drift_register(reporter: Reporter) -> None:
    text = DRIFT.read_text(encoding="utf-8")
    ids = DRIFT_ID_RE.findall(text)
    if len(ids) != len(set(ids)):
        reporter.error(DRIFT, "identificador DRIFT- duplicado en el registro")
    for target in {t for t in LINK_RE.findall(text) if not t.startswith(("http", "mailto"))}:
        if not (DRIFT.parent / target).resolve().exists():
            reporter.error(
                DRIFT, f"el registro enlaza a un archivo inexistente: {target}")


def main() -> int:
    reporter = Reporter()
    canon = collect_corpus(reporter)
    if not canon:
        reporter.error("01-archaeology/legacy-sifap",
                       "no se encontró ninguna fuente heredada como referencia")
        return 1

    checked = check_table(CHRONOLOGY, r"3\.1\.", canon,
                          reporter, full_date=True)
    checked += check_table(CHRONOLOGY, r"3\.2\.", canon,
                           reporter, full_date=True)
    checked += check_table(CHRONOLOGY, r"^## 4\.",
                           canon, reporter, full_date=True)
    checked += check_table(PROGRAMS_README, r"^## 1\.",
                           canon, reporter, full_date=False)
    check_corpus_span(canon, reporter)
    check_drift_register(reporter)

    print(
        f"\nPuerta de cronología: {len(canon)} artefactos heredados leídos, {checked} filas comprobadas.")
    if reporter.errors:
        print(f"FALLÓ: {len(reporter.errors)} error(es) de cronología.")
        for finding in reporter.errors:
            print(f"  - {finding}")
        return 1
    print("APROBADO: cada tabla del kit concuerda con las cabeceras de las fuentes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
