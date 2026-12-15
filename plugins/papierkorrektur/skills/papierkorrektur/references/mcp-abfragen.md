# MCP-Abfragen für den MUNIFY DELEGATOR

Werkzeuge: `whoami`, `graphql_schema`, `graphql_query` (Präfix je nach Installation), dazu
`upsertPaperReviewDraft` / `deletePaperReviewDraft` für **Korrekturentwürfe** und
Platzhalter (siehe unten), `paper_queue` für wartende Papiere samt Entwurfsstand, `agenda_item_context` für Gremientext
und Punkte zur Diskussion eines Themas (gremientext.md), `paper_reviews` für frühere Reviews
eines Papiers, `agenda_item_papers` für die anderen Papiere eines Themas und
`review_snippets` für die freigegebenen Textbausteine der Person (textbausteine.md; anlegen
und ändern mit `createReviewerSnippet` / `updateReviewerSnippet`, nur auf Wunsch). Alle Werkzeuge
und Abfragen nehmen die `conferenceId`. Getestet 2026-11, `paper_reviews` und
`agenda_item_papers` 2026-12.

## Gotchas

- ID-Filter: `{ eq: "…" }` (nicht `equals`).
- Enum-Filter direkt: `where: { status: SUBMITTED, type: POSITION_PAPER }`; `in` geht nicht.
- Sortieren: `orderBy: { updatedAt: asc }`, Versionen `orderBy: { version: desc }`.
- `Paper` lässt sich nicht nach Konferenz filtern – über Gremium → Tagesordnungspunkt gehen.
- Staat einer Delegation: `delegation.assignedRole.nationAlpha3Code` (klein, z. B. `eth`).
  `name` ist bei Staaten meist `null`; bei NA (`kind` ≠ `NATION`) steht dort der Name.
- `Paperreview.comments` und alle Personendaten sind **redacted**. Den Text früherer
  Reviews liefert `paper_reviews` (Namen der Reviewer maskiert), siehe unten.
- `findNextPaperToReview` ist nur für das Papier-Team erlaubt (sonst FORBIDDEN).

## Deeplinks

- Korrekturseite: `https://delegator.munify.cloud/dashboard/<conferenceId>/paperhub/<paperId>`
- Leseansicht: `https://delegator.munify.cloud/dashboard/<conferenceId>/paperhub/view/<paperId>`

Ins Dok kommt immer der Link zur **Korrekturseite**.

## Datenmodell (Auszug)

| Typ | Wichtige Felder |
|---|---|
| `Paper` | `id`, `type` (`POSITION_PAPER`, `WORKING_PAPER`, `INTRODUCTION_PAPER`), `status`, `firstSubmittedAt`, `updatedAt`, `delegation`, `agendaItem`, `versions` |
| `Paperversion` | `version`, `status`, `createdAt`, `content` (JSON-String), `reviews` |
| `Paperreview` | `statusBefore`, `statusAfter`, `createdAt`, `comments` (redacted) |
| `Committeeagendaitem` | `id`, `title`, `teaserText`, `discussionPoints`, `committee`, `papers` |
| `Committee` | `id`, `name`, `abbreviation` |

Status: `DRAFT` → `SUBMITTED` → `CHANGES_REQUESTED` ⇄ `REVISED` → `ACCEPTED`. Auch ein
angenommenes Papier kann erneut eingereicht werden (`ACCEPTED` → `REVISED`).
`content`: Positionspapier = TipTap-JSON, Arbeitspapier = Resolutions-JSON
(`preamble[]`, `operative[]` mit verschachtelten `subclauses`).

## Papiere auflösen

### a) Link
Aus `…/dashboard/<conferenceId>/paperhub/[view/]<paperId>` beide IDs nehmen → Abfrage „Ein Papier“.

### b) Nur Papier-ID
`whoami` → die Konferenzen der Reihe nach mit „Ein Papier“ probieren, bis eine antwortet.

### c) Land + Gremium + Konferenz
1. Konferenz über den Titel aus `whoami` (z. B. „MUN-SH 2027“).
2. Gremium über `findPapersGroupedByCommittee` (Name oder Kürzel).
3. Land in den ISO-alpha-3-Code übersetzen (Deutschland → `deu`, Äthiopien → `eth`).
4. Papiere des Gremiums laden und lokal nach `nationAlpha3Code` filtern:

```graphql
{
  committeeAgendaItems(where: { committeeId: { eq: "<COMMITTEE>" } }) {
    id title
    papers(where: { type: POSITION_PAPER }) {
      id type status updatedAt
      delegation { assignedRole { name nationAlpha3Code } }
    }
  }
}
```

Mehrere Treffer (mehrere Themen oder Typen) → nachfragen oder alle nehmen, wenn die Person
„alle“ gesagt hat.

### d) Nichts Bestimmtes → nächstes Papier eines Themas
Ohne Typwunsch: die DELEGATOR-Logik direkt.

```graphql
{
  findNextPaperToReview(agendaItemId: "<AGENDA_ITEM>") { id type status }
}
```

Mit Typwunsch dieselbe Logik nachbauen (neue Einreichungen vor Überarbeitungen, jeweils
das am längsten unberührte zuerst):

```graphql
{
  committeeAgendaItems(where: { id: { eq: "<AGENDA_ITEM>" } }) {
    submitted: papers(where: { type: POSITION_PAPER, status: SUBMITTED }, orderBy: { updatedAt: asc }, limit: 1) { id }
    revised:   papers(where: { type: POSITION_PAPER, status: REVISED },   orderBy: { updatedAt: asc }, limit: 1) { id }
  }
}
```

Erst `submitted`, sonst `revised`. Beides leer → „Für dieses Thema wartet kein Papier.“

**Die nächsten N Papiere:** dieselbe Abfrage mit `limit: N` in beiden Zweigen. Erst die
`submitted` nehmen; sind es weniger als N, mit `revised` in deren Reihenfolge auffüllen.

**Papiere, an denen schon jemand arbeitet, auslassen.** Die Abfragen oben kennen keine
Entwürfe. Bevorzugt darum `paper_queue` mit
`filter: { agendaItemId, type, status: [SUBMITTED], withoutOthersDrafts: true }`, bei zu
wenigen Treffern mit `status: [REVISED]` auffüllen. Wer `findNextPaperToReview` oder die
GraphQL-Abfrage nimmt, gleicht die Treffer mit `paper_queue` ab und überspringt Papiere mit
nicht leerem `othersWorkingOnIt` (SKILL.md, „Papier reservieren“). Wartet dann keins mehr,
sag das und nenne die Zahl der übersprungenen.

## Gremien und Themen einer Konferenz

Pro Gremium:

```graphql
{
  findPapersGroupedByCommittee(conferenceId: "<CONF>") { committee { id name abbreviation } }
  committeeAgendaItems(where: { committeeId: { eq: "<COMMITTEE>" } }) { id title }
}
```

Übersicht, wo Papiere warten (alle Themen der Konferenz, getestet 2026-11):

```graphql
{
  committeeAgendaItems(where: { committee: { conferenceId: { eq: "<CONF>" } } }) {
    id title committee { abbreviation }
    sub: papers(where: { status: SUBMITTED }) { id type }
    rev: papers(where: { status: REVISED })   { id type }
  }
}
```

Die Antwort kann groß werden (im Test über 400 Papiere). Für die Rückfrage an die Person nur
Zählungen pro Thema und Typ verwenden, keine ID-Listen.

## Ein Papier mit allen Versionen

```graphql
{
  paper(id: "<PAPER>") {
    id type status firstSubmittedAt updatedAt
    delegation { assignedRole { name nationAlpha3Code kind } }
    agendaItem { id title teaserText committee { name abbreviation } }
    versions(orderBy: { version: desc }) {
      version status createdAt content
      reviews { statusBefore statusAfter createdAt }
    }
  }
}
```

Bei vielen Versionen den Inhalt nur für die neuesten laden, den Verlauf ohne `content`:

```graphql
{
  paper(id: "<PAPER>") {
    id type status firstSubmittedAt updatedAt
    delegation { assignedRole { name nationAlpha3Code kind } }
    agendaItem { id title teaserText committee { name abbreviation } }
    verlauf: versions(orderBy: { version: desc }) {
      version status createdAt reviews { statusBefore statusAfter createdAt }
    }
    neu: versions(orderBy: { version: desc }, limit: 2) { version content }
  }
}
```

Ist die zuletzt bewertete Version (die mit dem jüngsten Review, egal ob Änderungen
angefordert oder angenommen) nicht unter den zwei neuesten, `neu` mit größerem `limit` erneut abfragen oder die Abfrage mit
allen Versionen nehmen – `papiertext.py --diff` meldet den Fall.

**Erst- oder Zweitkorrektur** entscheiden die Reviews, nicht die Versionsnummer: Hat keine
frühere Version ein Review, ist es eine Erstkorrektur (frühere Versionen waren Entwürfe oder
ohne Bewertung). Verglichen wird immer mit der zuletzt bewerteten Version.

## Frühere Reviews

`paper_reviews` mit `conferenceId` und `paperId`. Antwort: `paper` (Typ, Status, Rolle,
`agendaItemId`, `url`) und `versions` – **älteste zuerst**, je mit `reviews` (älteste
zuerst):

| Feld | Bedeutung |
|---|---|
| `reviewedAt` | Zeitpunkt des Reviews |
| `statusBefore`, `statusAfter` | z. B. `SUBMITTED` → `CHANGES_REQUESTED`, `REVISED` → `ACCEPTED` |
| `text` | Review-Text als Markdown; Grußnamen der Reviewer sind `[redacted]` |
| `textWithheld` | `true`: Text ließ sich nicht sicher maskieren, `text` ist `null` |
| `byYou` | das Review stammt von der aufrufenden Person |
| `publishedAs` | Team-Name, unter dem es verschickt wurde (sonst `null`) |

- Maßgeblich ist das **jüngste Review** über alle Versionen (letztes Element der letzten
  Version mit Reviews). Sein `statusAfter` entscheidet: `CHANGES_REQUESTED` →
  Zweitkorrektur, `ACCEPTED` → schon angenommen (SKILL.md, Schritt 2).
- Blockzitate im Review-Text (`> …`) sind Stellen der **damaligen** Version – sie müssen
  in der neuen nicht mehr vorkommen.
- Andere Namen als die maskierten können im Text stehen (z. B. von Delegierten).
  Nicht wiederholen, nicht ins Doc übernehmen.
- Ist ein Review `textWithheld`, die Person bitten, den Text aus dem DELEGATOR einzufügen
  (SKILL.md, Schritt 0).

## Papiere eines Themas (vergleichbare Positionen)

`agenda_item_papers` mit `conferenceId`, `agendaItemId` (vom Papier), `relatedTo` (das
korrigierte Papier) und optional `textOf` (bis zu 10 `paperId`s). Antwort:

- `messagingEnabled` – ob Delegationen sich im DELEGATOR schreiben können.
- `relatedTo` – Rolle, Regionalgruppe und Subregion des korrigierten Papiers.
- `papers` – alle Papiere, die Delegierte lesen können (keine Entwürfe), Positions- und
  Arbeitspapiere, **nächste zuerst**. Je Papier: `paperId`, `type`, `status`, `role`
  (alpha-3 klein, bei NA der Name), `roleKind`, `regionalGroup`, `region`, `subregion`,
  `relation` (`neighbour` / `sameSubregion` / `sameRegionalGroup` / `null`), `version`,
  `readUrl` (Leseansicht für Delegierte – **dieser** Link kommt ins Feedback),
  `reviewUrl` (Korrekturseite) und `text`, wenn in `textOf` angefragt.
- `relation` ist nur Geografie. Bündnisse, Blöcke und NA schätzt du selbst ein.

Zwei Schritte: erst ohne `textOf` die Liste, dann mit `textOf` die Texte der Kandidaten
(vergleichbare-positionen.md).

Dieselbe Liste (ohne `textOf`) beantwortet auch, ob die Delegation zum Thema **schon ein
Arbeitspapier** hat (feedback-vorlage.md, Schluss bei guten, angenommenen
Positionspapieren): Eintrag mit `type: WORKING_PAPER` und derselben `role` wie im
`relatedTo`. Entwürfe sind nicht dabei; fehlt der Eintrag, gilt: noch keins eingereicht. `status` des anderen Papiers nie ins Feedback schreiben.

Ebenso, ob ein Papier **doppelt eingereicht** ist (typische-probleme.md): ein anderer
Eintrag mit derselben `role` und demselben `type` wie das korrigierte Papier. Dessen
Reviews und Versionen dann mit „Ein Papier mit allen Versionen“ und `paper_reviews` holen,
um das ursprüngliche Papier zu bestimmen.

Wenn eine Abfrage mit einem Feld- oder Filterfehler scheitert, schlag den Typ mit
`graphql_schema` nach und korrigiere sie, statt zu raten.

## Platzhalter-Entwurf

Reserviert ein Papier, sobald seine Korrektur beginnt (SKILL.md, Schritt 0, „Papier
reservieren“).

1. **Prüfen, ob schon ein Entwurf da ist** – Pflicht, denn `upsertPaperReviewDraft`
   ersetzt einen eigenen Entwurf ohne Nachfrage. `paper_queue` mit
   `filter: { agendaItemId, role }` (bei Bedarf `type`, und `status` passend zum Papier)
   aufrufen und den Eintrag mit der `paperId` suchen:
   - Feld „eigener Entwurf“ gesetzt → **nichts anlegen** (Entwurf bestand schon).
   - `othersWorkingOnIt` nicht leer → anhalten und die Person fragen (SKILL.md).
   - Papier nicht in der Liste oder Lage unklar → **nichts anlegen**, kurz Bescheid geben.
2. **Anlegen** mit `upsertPaperReviewDraft`:
   - `conferenceId`, `paperId`
   - `statusAfter: CHANGES_REQUESTED` (vorsichtige Vorbelegung; Schritt 5 setzt die echte
     Klassifikation)
   - `content` genau:
     ```markdown
     **Platzhalter – Korrektur in Arbeit.**

     Dieser Entwurf reserviert das Papier, damit es nicht doppelt korrigiert wird. Bitte
     nicht abschicken; der Feedback-Text folgt.
     ```
   - `alongsideOtherDrafts: true` nur, wenn die Person trotz fremdem Entwurf „ja“ gesagt hat.
   - `overwriteAppEdits` **nie** setzen.
3. Antworten:
   - `CONFLICT` wegen fremdem Entwurf → Person fragen (SKILL.md).
   - `CONFLICT` wegen eigener Änderungen in der App → es gibt schon einen Entwurf; nichts
     tun, wie „Entwurf bestand schon“ behandeln.
   - `CONFLICT`, weil das Papier noch ein Entwurf (`DRAFT`) ist → kein Platzhalter.
   - `FORBIDDEN`/`NOT_FOUND` → einmal sagen, ohne Reservierung weiter.

Merk dir pro Papier, ob **du** den Platzhalter in dieser Sitzung angelegt hast. Nur dann
darf Schritt 5 ihn ersetzen und ein Abbruch ihn löschen (`deletePaperReviewDraft`, ohne
`overwriteAppEdits`).

## Korrekturentwurf anlegen

`upsertPaperReviewDraft` schreibt den **Korrekturentwurf** (Review-Entwurf) zu einem Papier
und ersetzt dabei den eigenen Entwurf. Abgeschickt wird er erst von der vorsitzenden Person
im DELEGATOR. Nur in SKILL.md, Schritt 5 benutzen – nach Zustimmung – und nur, wenn der
vorhandene Entwurf dein eigener, unveränderter Platzhalter ist (oder gar keiner da ist und
vorher nachweislich keiner da war). Einen anderen bestehenden Entwurf nie überschreiben.

- Heißt das Werkzeug in deiner Installation anders, in der Werkzeugliste des
  DELEGATOR-Servers suchen (Name enthält „draft“ und „review“). Den Namen nicht raten.
- **Eingabeschema lesen**, bevor du es aufrufst: welche IDs es braucht (`paperId`, ggf.
  `conferenceId` oder Version), in welchem Format der Text erwartet wird (Markdown, HTML,
  TipTap-JSON) und ob es eine Statusempfehlung (`ACCEPTED` / `CHANGES_REQUESTED`) nimmt.
  Text im verlangten Format übergeben; Blockzitate bleiben Zitate (in HTML `<blockquote>`,
  in TipTap `blockquote`-Knoten), Grußformel nach feedback-vorlage.md.
- Gehört der Entwurf zu einer Version, die **bewertete Version** übergeben (die neueste).
- Fehler `FORBIDDEN`/fehlende Rechte: Die Person darf für dieses Gremium keine Reviews
  schreiben oder KI-Assistenten sind nicht freigeschaltet – sagen, nicht wiederholen.
- Nach dem Anlegen den Deeplink zur Korrekturseite nennen; dort liegt der Entwurf.
