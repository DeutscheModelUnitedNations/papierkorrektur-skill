#!/usr/bin/env python3
"""Macht Papiere aus dem MUNIFY DELEGATOR lesbar und vergleicht Versionen.

Eingabe (Datei, `-`/`--stdin` oder ohne Datei: stdin), eins von:
  - GraphQL-Antwort mit `versions { version status content reviews { statusAfter createdAt } }`
  - nur das `content`-Feld einer Version (der JSON-String, mit oder ohne Anführungszeichen)
  - Klartext (oder `--text`): nur Wortzahl
Erkannt werden TipTap-JSON (Positionspapier) und Resolutions-JSON (Arbeitspapier, auch Altformat).

Aufrufe:
  papiertext.py antwort.json               neueste Version als Markdown + Wortzahlen + Formalprüfung
  papiertext.py content.json               dasselbe für ein einzelnes content
  echo '<content>' | papiertext.py -       dasselbe über stdin
  papiertext.py --text < text.txt          Klartext: nur Wortzahl
  papiertext.py antwort.json --version 2   eine bestimmte Version
  papiertext.py antwort.json --diff        Änderungen gegenüber der zuletzt bewerteten Version
  papiertext.py antwort.json --diff --version 3 --gegen 1
  papiertext.py --form --klassifikation ueberarbeiten --ausser klassisch,leitfragen --zuletzt leitfragen
                                           zufällige Feedback-Form, Einstieg und Schluss
                                           (Listen aus references/feedback-formen.md;
                                           --ohne-szenen: nichts Erzählerisches)

Satzzeichen am Absatzende prüft das Skript bei Arbeitspapieren nicht: der DELEGATOR speichert
sie nicht, die Vorschau setzt `,` `;` `.` selbst.

Der ausgegebene Text ist wörtlich (ohne Formatierungszeichen), damit Zitate im
DELEGATOR über „Im Papier finden“ wiedergefunden werden.
Nur Standardbibliothek.
"""
from __future__ import annotations

import argparse
import difflib
import json
import random
import re
import unicodedata
from pathlib import Path
import string
import sys
from dataclasses import dataclass, field
from typing import Any

SUMMARY_LIMIT = 150


# --------------------------------------------------------------------------- Laden

def _parse(value: Any) -> Any:
    while isinstance(value, str):
        try:
            value = json.loads(value)
        except json.JSONDecodeError:
            return value
    return value


def _is_tiptap(obj: Any) -> bool:
    return isinstance(obj, dict) and obj.get("type") == "doc"


def _is_resolution(obj: Any) -> bool:
    return isinstance(obj, dict) and isinstance(obj.get("preamble"), list) and isinstance(obj.get("operative"), list)


@dataclass
class VersionMeta:
    status: str | None = None
    reviewed: bool | None = None  # None = Reviews nicht abgefragt
    changes_requested: bool = False
    accepted: bool = False  # das letzte Review dieser Version hat angenommen


META: dict[int, VersionMeta] = {}


def find_versions(data: Any) -> dict[int, Any]:
    """Sammelt {versionsnummer: inhalt}. Rohes Dokument → Version 0.

    Füllt nebenbei META mit Status und Reviews je Version, falls abgefragt.
    """
    data = _parse(data)
    if _is_tiptap(data) or _is_resolution(data):
        return {0: data}
    found: dict[int, Any] = {}

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            if "version" in node and ("reviews" in node or "status" in node or "content" in node):
                nr = int(node["version"])
                reviews = node.get("reviews")
                meta = META.setdefault(nr, VersionMeta())
                meta.status = node.get("status", meta.status)
                if isinstance(reviews, list):
                    rs = [r for r in reviews if isinstance(r, dict)]
                    meta.reviewed = len(rs) > 0
                    meta.changes_requested = any(r.get("statusAfter") == "CHANGES_REQUESTED" for r in rs)
                    # `createdAt` (GraphQL) bzw. `reviewedAt` (paper_reviews); ohne Datum zählt die Reihenfolge
                    last = max(enumerate(rs), key=lambda ir: (str(ir[1].get("createdAt") or ir[1].get("reviewedAt") or ""), ir[0]),
                               default=(0, None))[1]
                    meta.accepted = bool(last and last.get("statusAfter") == "ACCEPTED")
            if "content" in node and "version" in node:
                content = _parse(node["content"])
                if _is_tiptap(content) or _is_resolution(content):
                    found[int(node["version"])] = content
            for value in node.values():
                if isinstance(value, (dict, list)):
                    walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(data)
    if not found:
        # Ein `content` ohne `version` (z. B. nur das Feld abgefragt)
        def first_content(node: Any) -> Any:
            if isinstance(node, dict):
                if "content" in node:
                    c = _parse(node["content"])
                    if _is_tiptap(c) or _is_resolution(c):
                        return c
                for v in node.values():
                    r = first_content(v)
                    if r is not None:
                        return r
            elif isinstance(node, list):
                for v in node:
                    r = first_content(v)
                    if r is not None:
                        return r
            return None

        c = first_content(data)
        if c is not None:
            found[0] = c
    return found


# --------------------------------------------------------------------------- Modell

@dataclass
class Section:
    title: str
    question: str = ""
    paragraphs: list[str] = field(default_factory=list)

    @property
    def words(self) -> int:
        return sum(_words(p) for p in self.paragraphs)


def _words(text: str) -> int:
    return len(re.findall(r"\w[\w'’-]*", text))


def _inline(node: dict) -> str:
    out = []
    for child in node.get("content", []) or []:
        ctype = child.get("type")
        if ctype == "text":
            out.append(child.get("text", ""))
        elif ctype == "hardBreak":
            out.append("\n")
        else:
            out.append(_inline(child))
    return "".join(out).strip()


def _list_lines(node: dict, depth: int = 0) -> list[str]:
    lines = []
    ordered = node.get("type") == "orderedList"
    for i, item in enumerate(node.get("content", []) or [], start=1):
        prefix = f"{i}." if ordered else "-"
        first = True
        for child in item.get("content", []) or []:
            if child.get("type") in ("orderedList", "bulletList"):
                lines.extend(_list_lines(child, depth + 1))
            else:
                text = _inline(child)
                if text:
                    lines.append(("    " * depth) + (f"{prefix} " if first else "  ") + text)
                    first = False
    return lines


def sections_from_tiptap(doc: dict) -> list[Section]:
    """Positionspapier: die oberste nummerierte Liste gibt die Abschnitte vor.

    Erster Absatz eines Listenpunkts = Leitfrage, Rest = Antwort. Absätze nach der
    Liste gehören zum letzten Abschnitt (häufig rutscht die Zusammenfassung dorthin).
    """
    sections: list[Section] = []
    preface = Section("Vor den Abschnitten")

    def target() -> Section:
        return sections[-1] if sections else preface

    for block in doc.get("content", []) or []:
        btype = block.get("type")
        if btype == "orderedList" and not sections:
            for i, item in enumerate(block.get("content", []) or [], start=1):
                paras = item.get("content", []) or []
                question = _inline(paras[0]) if paras else ""
                title = question.split(":", 1)[0].strip() or f"Abschnitt {i}"
                sec = Section(title, question)
                for para in paras[1:]:
                    if para.get("type") in ("orderedList", "bulletList"):
                        sec.paragraphs.extend(_list_lines(para))
                    else:
                        text = _inline(para)
                        if text:
                            sec.paragraphs.append(text)
                sections.append(sec)
        elif btype == "heading":
            sections.append(Section(_inline(block)))
        elif btype in ("orderedList", "bulletList"):
            target().paragraphs.extend(_list_lines(block))
        else:
            text = _inline(block)
            if text:
                target().paragraphs.append(text)
    if not sections:
        preface.title = "Fließtext"
    return ([preface] if preface.paragraphs else []) + sections


_LETTERS = string.ascii_lowercase


def _roman(n: int) -> str:
    vals = [(10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out


def _label(depth: int, i: int) -> str:
    if depth == 1:
        return f"{_LETTERS[(i - 1) % 26]})"
    if depth == 2:
        return f"{_roman(i)}."
    return f"{i}."


def _blocks_lines(blocks: list, depth: int) -> list[str]:
    lines = []
    for block in blocks or []:
        if block.get("type") == "text":
            lines.append(block.get("content", "").strip())
        elif block.get("type") == "subclauses":
            for j, sub in enumerate(block.get("items", []) or [], start=1):
                sub_lines = _blocks_lines(sub.get("blocks", []), depth + 1)
                if sub_lines:
                    sub_lines[0] = ("    " * (depth + 1)) + _label(depth + 1, j) + " " + sub_lines[0].lstrip()
                    lines.extend(sub_lines)
    return lines


def _legacy_lines(subs: list, depth: int) -> list[str]:
    lines = []
    for j, sub in enumerate(subs or [], start=1):
        lines.append(("    " * (depth + 1)) + _label(depth + 1, j) + " " + sub.get("content", "").strip())
        lines.extend(_legacy_lines(sub.get("children", []), depth + 1))
    return lines


def sections_from_resolution(res: dict) -> list[Section]:
    pre = Section("Präambel")
    for i, clause in enumerate(res.get("preamble", []) or [], start=1):
        pre.paragraphs.append(f"P{i}. {clause.get('content', '').strip()}")
    op = Section("Operativer Teil")
    for i, clause in enumerate(res.get("operative", []) or [], start=1):
        if "blocks" in clause:
            lines = _blocks_lines(clause.get("blocks", []), 0)
        else:  # Altformat
            lines = [clause.get("content", "").strip()] + _legacy_lines(clause.get("subClauses", []), 0)
        if lines:
            lines[0] = f"{i}. {lines[0]}"
            op.paragraphs.append("\n".join(lines))
    return [pre, op]


def to_sections(content: Any) -> tuple[str, list[Section]]:
    if _is_resolution(content):
        return "Arbeitspapier", sections_from_resolution(content)
    return "Positionspapier", sections_from_tiptap(content)


# --------------------------------------------------------------------------- Ausgabe

def render(kind: str, sections: list[Section], committee: str | None = None) -> str:
    out = []
    for sec in sections:
        out.append(f"## {sec.title}\n")
        if sec.question:
            out.append(f"> {sec.question}\n")
        for para in sec.paragraphs:
            out.append(para + "\n")
    out.append("---\n")
    out.append("| Abschnitt | Wörter | Hinweis |\n|---|---|---|")
    for sec in sections:
        hint = ""
        if sec.title.lower().startswith("zusammenfassung") and sec.words > SUMMARY_LIMIT:
            hint = f"über {SUMMARY_LIMIT}"
        elif sec.words == 0:
            hint = "leer"
        if kind == "Arbeitspapier":
            hint = (hint + "; " if hint else "") + f"{len(sec.paragraphs)} Absätze"
        out.append(f"| {sec.title} | {sec.words} | {hint} |")
    total = sum(s.words for s in sections)
    out.append(f"\n{kind}, insgesamt {total} Wörter.")
    checks = formal_checks(kind, sections, total)
    if checks:
        out.append("\n### Formalprüfung (automatisch)\n")
        out.extend(f"- {'✓' if ok else '✗'} {text}" for ok, text in checks)
        if kind == "Arbeitspapier":
            out.append("- – Satzzeichen am Absatzende: nicht prüfbar (setzt der DELEGATOR selbst)")
    return "\n".join(out)


def _first_line(paragraph: str) -> str:
    return re.sub(r"^(P?\d+\.)\s*", "", paragraph.split("\n")[0]).strip()


def formal_checks(kind: str, sections: list[Section], total: int) -> list[tuple[bool, str]]:
    """Mechanisch prüfbare Punkte aus dem Korrekturleitfaden."""
    if kind == "Positionspapier":
        checks = [(300 <= total <= 500, f"Länge 300–500 Wörter (ist: {total})")]
        for sec in sections:
            if sec.title.lower().startswith("zusammenfassung"):
                checks.append((sec.words <= SUMMARY_LIMIT, f"Zusammenfassung ≤ {SUMMARY_LIMIT} Wörter (ist: {sec.words})"))
        return checks
    pre = next((s for s in sections if s.title == "Präambel"), Section(""))
    op = next((s for s in sections if s.title == "Operativer Teil"), Section(""))
    checks = [
        (len(pre.paragraphs) >= 3, f"Präambel ≥ 3 Absätze (ist: {len(pre.paragraphs)})"),
        (len(op.paragraphs) >= 5, f"Operativer Teil ≥ 5 Absätze (ist: {len(op.paragraphs)})"),
    ]
    def bad(paras, test):
        return [i for i, p in enumerate(paras, start=1) if not test(p)]
    up = bad(pre.paragraphs + op.paragraphs, lambda p: not _first_line(p)[:1].isupper())
    checks.append((not up, "Alle Absätze beginnen klein" + (f" (groß: {', '.join(_nr(i, len(pre.paragraphs)) for i in up)})" if up else "")))
    # Satzzeichen am Absatzende: nicht prüfbar (setzt der DELEGATOR beim Anzeigen selbst).
    return checks


def _nr(i: int, n_pre: int) -> str:
    return f"P{i}" if i <= n_pre else str(i - n_pre)


def _ratio(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, a, b).ratio()


def render_diff(old: list[Section], new: list[Section], v_old: int, v_new: int) -> str:
    out = [f"# Änderungen Version {v_old} → {v_new}\n",
           "| Abschnitt | Wörter vorher | Wörter jetzt | Änderung |", "|---|---|---|---|"]
    old_by = {s.title: s for s in old}
    new_by = {s.title: s for s in new}
    for title in list(dict.fromkeys([s.title for s in new] + [s.title for s in old])):
        o, n = old_by.get(title), new_by.get(title)
        if o and not n:
            out.append(f"| {title} | {o.words} | – | gestrichen |")
        elif n and not o:
            out.append(f"| {title} | – | {n.words} | neu |")
        else:
            r = _ratio("\n".join(o.paragraphs), "\n".join(n.paragraphs))
            kept = all(p in n.paragraphs for p in o.paragraphs)
            if r == 1:
                label = "unverändert"
            elif kept:
                label = f"ergänzt (+{len(n.paragraphs) - len(o.paragraphs)} Absätze)"
            else:
                label = "leicht geändert" if r > 0.9 else "überarbeitet" if r > 0.5 else "neu geschrieben"
            out.append(f"| {title} | {o.words} | {n.words} | {label}, {r:.0%} gleich |")

    if all(o.paragraphs == n.paragraphs for o, n in ((old_by.get(t), new_by.get(t)) for t in new_by) if o) \
            and old_by.keys() == new_by.keys():
        out.append(f"\nVersion {v_new} ist textgleich mit Version {v_old} (erneut eingereicht ohne Änderung).")
        return "\n".join(out)

    out.append("\n## Geänderte Absätze\n")
    for title in [s.title for s in new]:
        o, n = old_by.get(title), new_by.get(title)
        if not o:
            continue
        sm = difflib.SequenceMatcher(None, o.paragraphs, n.paragraphs)
        changes = []
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                continue
            for p in o.paragraphs[i1:i2]:
                changes.append(f"- vorher: {p[:300]}")
            for p in n.paragraphs[j1:j2]:
                changes.append(f"+ jetzt: {p[:300]}")
        if changes:
            out.append(f"### {title}\n")
            out.extend(changes)
            out.append("")
    return "\n".join(out)


def _same(a: Any, b: Any) -> bool:
    return [(x.title, x.paragraphs) for x in to_sections(a)[1]] == [(x.title, x.paragraphs) for x in to_sections(b)[1]]


def _history(numbers: list[int], versions: dict[int, Any], v_new: int) -> list[str]:
    """Hinweise für die Metadaten: Erst-/Zweitkorrektur, Entwürfe, textgleiche Folgeversionen."""
    notes = []
    known = sorted(set(numbers) | set(META))
    older = [n for n in known if n < v_new]
    if not META or any(META[n].reviewed is None for n in older if n in META) or any(n not in META for n in older):
        if older:
            notes.append("Reviews nicht in der Eingabe – Erst-/Zweitkorrektur nicht bestimmbar.")
    else:
        reviewed = [n for n in older if META[n].reviewed]
        drafts = [n for n in older if META[n].status == "DRAFT"]
        if not reviewed:
            notes.append("Erstkorrektur" + (f" (Versionen {older[0]}–{older[-1]} waren Entwürfe)" if older and drafts == older
                                            else f" (frühere Versionen ohne Review: {', '.join(map(str, older))})" if older else ""))
        else:
            notes.append(f"Zweitkorrektur: zuletzt bewertet wurde Version {reviewed[-1]}.")
            if META[reviewed[-1]].accepted:
                notes.append(f"Nach Annahme erneut eingereicht: Version {reviewed[-1]} war schon angenommen. "
                             "Wieder annehmen, wenn sie nicht schlechter geworden ist (SKILL.md, „Schon angenommen“).")
    if older and older[-1] in versions and _same(versions[older[-1]], versions[v_new]):
        notes.append(f"Version {v_new} ist textgleich mit Version {older[-1]}.")
    return notes


def _last_reviewed(numbers: list[int], v_new: int) -> int | None:
    """Die zuletzt bewertete Vorversion – auch wenn das Review sie angenommen hat."""
    older = [n for n in sorted(set(numbers) | set(META)) if n < v_new]
    rv = [n for n in older if META.get(n) and META[n].reviewed]
    return rv[-1] if rv else None


# --------------------------------------------------------------------------- Feedback-Form

FORMEN_DATEI = Path(__file__).resolve().parent.parent / "references" / "feedback-formen.md"
KLASSIFIKATIONEN = {"akzeptiert": "akzeptiert", "ueberarbeiten": "ueberarbeiten", "überarbeiten": "ueberarbeiten"}


def _key(name: str) -> str:
    """„Am Papier entlang“, „am-papier-entlang“ und „AmPapierEntlang“ → „ampapierentlang“."""
    name = name.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    name = unicodedata.normalize("NFKD", name)
    return re.sub(r"[^a-z0-9]", "", name)


def lese_auswahl(pfad: Path = FORMEN_DATEI) -> dict[str, list[tuple[str, str, str]]]:
    """Liest die Tabellen unter „## Auswahl“: {"Formen": [(Name, passt zu, Familie), …], …}."""
    tabellen: dict[str, list[tuple[str, str, str]]] = {}
    im_abschnitt, aktuell = False, None
    for zeile in pfad.read_text(encoding="utf-8").splitlines():
        if zeile.startswith("## "):
            im_abschnitt = zeile[3:].strip() == "Auswahl"
            aktuell = None
        elif im_abschnitt and zeile.startswith("### "):
            aktuell = zeile[4:].strip()
            tabellen[aktuell] = []
        elif im_abschnitt and aktuell and zeile.startswith("|"):
            zellen = [z.strip() for z in zeile.strip().strip("|").split("|")]
            if len(zellen) < 2 or zellen[0] == "Name" or set(zellen[0]) <= set("-: "):
                continue
            familie = zellen[2] if len(zellen) >= 4 else ""
            tabellen[aktuell].append((zellen[0], zellen[1], "" if familie in ("–", "-") else familie))
    return tabellen


def _passt(passt_zu: str, klassifikation: str | None) -> bool:
    return klassifikation is None or _key(passt_zu) in ("beide", klassifikation)


SZENE = "Szene"


def waehle_form(klassifikation: str | None, ausser: list[str], seed: int | None,
                zuletzt: str | None = None, szenen: bool = True) -> tuple[list[str], list[str]]:
    """Gibt (Ausgabezeilen, Warnungen) zurück.

    Regeln (references/feedback-formen.md, „Szenen“): erst die Familie ziehen, dann die Form;
    nach einer Szenen-Form (--zuletzt) keine Szene; zu einer Szenen-Form kein Szenen-Einstieg;
    Szenen-Schluss nur, wenn Form oder Einstieg eine Szene sind; --ohne-szenen schließt alle aus.
    """
    tabellen = lese_auswahl()
    warnungen = []
    for teil in ("Formen", "Einstiege", "Schlüsse"):
        if not tabellen.get(teil):
            raise SystemExit(f"Tabelle „{teil}“ fehlt in {FORMEN_DATEI}.")
    rng = random.Random(seed)
    bekannt = {_key(n) for teil in tabellen.values() for n, _, _ in teil}
    aus = {_key(a) for a in ausser if a.strip()}
    for a in sorted(aus - bekannt):
        warnungen.append(f"Unbekannter Name in --ausser: {a} (bekannt: {', '.join(sorted(bekannt))})")
    familie_von = {_key(n): f for n, _, f in tabellen["Formen"]}
    if zuletzt and _key(zuletzt) not in familie_von:
        warnungen.append(f"Unbekannte Form in --zuletzt: {zuletzt}")
    szene_gesperrt = not szenen or familie_von.get(_key(zuletzt or "")) == SZENE

    def kandidaten(teil: str, erlaubt) -> list[tuple[str, str]]:
        passend = [(n, f) for n, p, f in tabellen[teil] if _passt(p, klassifikation) and erlaubt(f)]
        frei = [(n, f) for n, f in passend if _key(n) not in aus]
        if not frei:
            if passend:
                warnungen.append(f"{teil}: alle passenden sind ausgeschlossen – Auswahl ohne --ausser.")
            frei = passend
        return frei

    formen = kandidaten("Formen", lambda f: not (szene_gesperrt and f == SZENE))
    familien = sorted({f for _, f in formen})
    familie = rng.choice(familien)
    form = rng.choice([n for n, f in formen if f == familie])
    einstieg, einstieg_familie = rng.choice(
        kandidaten("Einstiege", lambda f: f != SZENE or (szenen and familie != SZENE)))
    szene_im_text = SZENE in (familie, einstieg_familie)
    schluss, _ = rng.choice(kandidaten("Schlüsse", lambda f: f != SZENE or szene_im_text))
    return [f"Form: {form}", f"Einstieg: {einstieg}", f"Schluss: {schluss}"], warnungen


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("datei", nargs="?", help="GraphQL-Antwort, content oder Klartext; '-' oder leer = stdin")
    ap.add_argument("--stdin", action="store_true", help="Eingabe von stdin lesen")
    ap.add_argument("--text", action="store_true", help="Eingabe ist Klartext: nur Wortzahl")
    ap.add_argument("--version", type=int, help="Version (Standard: neueste)")
    ap.add_argument("--diff", action="store_true", help="Änderungen gegenüber der zuletzt bewerteten Version")
    ap.add_argument("--gegen", type=int, help="Vergleichsversion für --diff (statt der zuletzt bewerteten)")
    ap.add_argument("--form", action="store_true",
                    help="zufällige Feedback-Form mit Einstieg und Schluss ziehen (keine Eingabe nötig)")
    ap.add_argument("--klassifikation", type=str.lower, choices=sorted(KLASSIFIKATIONEN),
                    help="mit --form: nur Formen, die zu akzeptiert bzw. ueberarbeiten passen")
    ap.add_argument("--ausser", default="",
                    help="mit --form: Formen, Einstiege und Schlüsse ausschließen, kommagetrennt")
    ap.add_argument("--zuletzt", help="mit --form: Form des vorigen Papiers (nach einer Szene keine Szene)")
    ap.add_argument("--ohne-szenen", action="store_true",
                    help="mit --form: keine erzählerischen Formen, Einstiege und Schlüsse (Familie Szene)")
    ap.add_argument("--seed", type=int, help="mit --form: fester Zufallswert (für Tests)")
    args = ap.parse_args()

    if args.form:
        zeilen, warnungen = waehle_form(KLASSIFIKATIONEN.get(args.klassifikation or ""),
                                        args.ausser.split(","), args.seed,
                                        zuletzt=args.zuletzt, szenen=not args.ohne_szenen)
        for w in warnungen:
            print(w, file=sys.stderr)
        print("\n".join(zeilen))
        return 0
    if args.klassifikation or args.ausser or args.seed is not None or args.zuletzt or args.ohne_szenen:
        ap.error("--klassifikation, --ausser, --zuletzt, --ohne-szenen und --seed gehen nur mit --form")

    if args.stdin or not args.datei or args.datei == "-":
        raw = sys.stdin.read()
    else:
        raw = open(args.datei, encoding="utf-8").read()

    versions = {} if args.text else find_versions(raw)
    if not versions:
        if not args.text and raw.lstrip()[:1] in "{[\"" and raw.strip():
            print("Kein Papierinhalt gefunden (weder TipTap- noch Resolutions-JSON).", file=sys.stderr)
            return 1
        text = raw.strip()
        sec = Section("Fließtext", paragraphs=[p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()])
        print(f"Klartext: {sec.words} Wörter in {len(sec.paragraphs)} Absätzen.")
        print("Formalprüfung nur mit content-JSON; sonst von Hand nach Checkliste.")
        return 0

    numbers = sorted(versions)
    v_new = args.version if args.version is not None else numbers[-1]
    if v_new not in versions:
        print(f"Version {v_new} nicht in der Eingabe. Vorhanden: {numbers}", file=sys.stderr)
        return 1
    kind, new_sections = to_sections(versions[v_new])

    if not args.diff:
        print(f"<!-- Version {v_new} von {numbers} -->\n")
        for note in _history(numbers, versions, v_new):
            print(f"> {note}")
        print()
        print(render(kind, new_sections))
        return 0

    if args.gegen is not None:
        v_old = args.gegen
    elif META and all(m.reviewed is not None for m in META.values()):
        v_old = _last_reviewed(numbers, v_new)
        if v_old is None:
            print("Keine bewertete Vorversion – Erstkorrektur, kein Abschnitt „Was hat sich geändert“.")
            return 0
        if v_old not in versions:
            print(f"Zuletzt bewertet wurde Version {v_old}; deren content fehlt in der Eingabe – mit abfragen.",
                  file=sys.stderr)
            return 1
    else:
        older = [n for n in numbers if n < v_new]
        v_old = older[-1] if older else None
        if v_old is not None:
            print("<!-- Reviews nicht abgefragt: Vergleich mit der direkten Vorversion -->")
    if v_old is None or v_old not in versions:
        print(f"Keine Vergleichsversion. Vorhanden: {numbers} – Versionen mit abfragen.", file=sys.stderr)
        return 1
    _, old_sections = to_sections(versions[v_old])
    print(render_diff(old_sections, new_sections, v_old, v_new))
    return 0


if __name__ == "__main__":
    sys.exit(main())
