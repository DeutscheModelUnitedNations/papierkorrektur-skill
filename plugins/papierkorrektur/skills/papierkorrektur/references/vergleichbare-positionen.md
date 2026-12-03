# Vergleichbare Positionen

Bei einer **Erstkorrektur** schaust du nach links und rechts: Haben naheliegende Staaten
oder Akteure im selben Thema ein Papier mit einer klar ähnlichen Position? Wenn ja, bekommt
die Delegation einen kurzen, **optionalen** Absatz im Feedback. Er weist auf diese Papiere
hin und ermutigt, sie zu lesen und Kontakt aufzunehmen. So finden Delegationen schon vor der
Konferenz Verbündete.

Der Absatz ist eine Ausnahme, kein fester Baustein. Er kommt **nur bei einem starken
Treffer**. Bei den meisten Papieren gibt es keinen, und dann steht im Feedback nichts davon.

## Wann

- **Nur Erstkorrektur.** Bei Zweitkorrekturen und bei erneut eingereichten, schon
  angenommenen Papieren entfällt der Schritt.
- **Nur ein starker Treffer zählt** (siehe unten). Dasselbe Thema allein oder ein Satz,
  den jedes Papier enthält, reicht nicht.
- **Unabhängig von der Klassifikation.** Bei „Bitte überarbeiten“ steht der Absatz nach den
  Kernpunkten und lenkt nicht von ihnen ab.

## Kandidaten holen

Mit `agenda_item_papers` (mcp-abfragen.md, „Papiere eines Themas“):

1. Einmal **ohne** `textOf`, mit `relatedTo: <paperId>`. Die Antwort listet alle Papiere,
   die Delegierte lesen können (Positions- und Arbeitspapiere), mit Regionalgruppe, Region,
   Subregion und `relation` (`neighbour`, `sameSubregion`, `sameRegionalGroup`).
2. Kandidaten wählen, höchstens 10:
   - geografisch nah: zuerst `neighbour`, dann `sameSubregion`, dann `sameRegionalGroup`;
   - **politisch nah**, auch wenn weit weg: gemeinsame Bündnisse und Blöcke (EU, AU, ASEAN,
     Arabische Liga, G77, BRICS, NATO, OIC, kleine Inselstaaten …) und bekannte gemeinsame
     Linien im Thema. Das schätzt du aus deinem Wissen, das Werkzeug liefert es nicht;
   - **Nichtstaatliche Akteure** (`roleKind` ≠ `NATION`): passt ihr Anliegen zum Thema
     des Staates (z. B. eine Menschenrechtsorganisation zu einem Staat mit
     Menschenrechtsfokus), sind sie Kandidaten. Umgekehrt gilt das auch: Bei einem NA-Papier
     kommen Staaten in Frage, deren Position zum Anliegen passt.
3. Ein zweites Mal mit `textOf: [<Kandidaten>]` die Texte holen und lesen.

Hat das Thema keine weiteren lesbaren Papiere, ist der Schritt erledigt.

## Was ein starker Treffer ist

Ein starker Treffer liegt nur vor, wenn **beides** stimmt:
- **Nähe:** geografisch oder politisch naheliegend (oben), und
- **gleiche Position:** beide Papiere fordern dieselbe konkrete Maßnahme, vertreten dieselbe
  klare Haltung zu einem Punkt zur Diskussion oder ergänzen sich offensichtlich
  (z. B. das eine bietet Finanzierung an, das andere braucht sie).

Kein Treffer sind:
- dasselbe Thema oder dieselben allgemeinen Ziele („Frieden“, „nachhaltige Entwicklung“),
- Gemeinsamkeiten, die du nur vermutest, ohne sie in beiden Texten zu finden,
- Papiere, deren Position der des korrigierten Papiers in diesem Punkt widerspricht.

Im Zweifel: kein Treffer. Höchstens **zwei** Papiere nennen, das stärkste zuerst.

## Im Doc

- Im Abschnitt **Bewertung** eine Zeile „Vergleichbare Positionen:“ mit dem Ergebnis, z. B.
  „starker Treffer: Äthiopien (Nachbar, beide fordern einen regionalen Wasserfonds)“ oder
  „geprüft: 6 Papiere, kein starker Treffer“. So sieht die vorsitzende Person, dass geprüft
  wurde.
- Bei einem Treffer: ein Kommentar `? Unsicher (Vergleich):` am optionalen Absatz im
  Feedback-Text. Er nennt die Belegstelle im anderen Papier (kurzes wörtliches Zitat), damit
  die Person den Vergleich schnell prüfen kann.

## Im Feedback-Text

Der Absatz steht **vor dem Schluss**, als eigener Absatz. Direkt davor steht im Doc eine
kursive Kennzeichnungszeile, damit die vorsitzende Person ihn sofort sieht und leicht
streichen kann:

```markdown
*Optionaler Absatz – vergleichbare Positionen (vor dem Anlegen des Entwurfs frage ich nach):*

<der Absatz>
```

Die Kennzeichnungszeile kommt nie in den DELEGATOR-Entwurf. Ob der Absatz selbst hineinkommt,
fragst du vor dem Anlegen nach (SKILL.md, Schritt 5).

Inhalt des Absatzes (2–4 Sätze, Siezen, keine Etiketten):
- welche Delegation(en) und **was** sie ähnlich sehen – konkret, gern mit kurzem Zitat aus
  deren Papier (wörtlich, aber als normales Zitat in Anführungszeichen, **kein**
  Blockzitat: Blockzitate im DELEGATOR suchen im eigenen Papier),
- der Link zum Papier, als Markdown-Link mit `readUrl` (die Leseansicht, die Delegierte
  öffnen können), z. B. `[Positionspapier Äthiopiens](<readUrl>)`,
- die Ermutigung, das Papier zu lesen und Kontakt aufzunehmen:
  - `messagingEnabled: true` → konkret: „Über die Nachrichten im DELEGATOR können Sie die
    Delegation direkt anschreiben.“
  - sonst allgemein: „Sprechen Sie die Delegation gern vor oder in der ersten Sitzung an.“

Beispielton, keine Vorlage:
> Übrigens: Auch Äthiopien setzt sich in seinem
> [Positionspapier](https://…/paperhub/view/…) für einen regionalen Wasserfonds ein. Es
> lohnt sich, dieses Papier zu lesen. Über die Nachrichten im DELEGATOR können Sie die
> Delegation direkt anschreiben – vielleicht finden Sie hier erste Verbündete für die
> Konferenz.

Keine Namen von Personen, keine Bewertung des anderen Papiers, kein Hinweis auf dessen
Status („angenommen“, „muss überarbeitet werden“).
