# Feedback-Formen

Hier steht, **wie** ein Feedback-Text gebaut sein kann. **Was** hineingehört (Lob, Kernpunkte,
Zitate, Klassifikation), steht schon fest, bevor du eine Form wählst
([feedback-vorlage.md](feedback-vorlage.md), „Feste Regeln“). Die Form ändert nur Aufbau und
Ton, nie die Bewertung.

Gewählt wird per Skript (SKILL.md, Schritt 3):

```bash
python3 <skill-ordner>/scripts/papiertext.py --form --klassifikation ueberarbeiten --ausser klassisch,"mit Dank beginnen" --zuletzt klassisch
```

Ohne Shell wählst du selbst: eine Form, einen Einstieg und einen Schluss, die in der
Sitzung noch nicht vorkamen, Klassisch nicht, wenn sie schon dran war, und die
Szenen-Regeln unten. Ohne Szenen (`--ohne-szenen`), wenn die Person nichts Erzählerisches
möchte.

Die Beispielabsätze zeigen den Ton, keine Vorlage. Übernimm keine Sätze daraus.

## Auswahl

Das Skript liest die drei Tabellen dieses Abschnitts. Spalte „passt zu“: `beide`,
`Akzeptiert` oder `Überarbeiten`. Spalte „Familie“: `Szene` oder `–`. Neue Zeilen hier
eintragen, nicht im Skript. Namen müssen über alle drei Tabellen eindeutig sein, weil
`--ausser` sie gemeinsam nimmt.

### Formen

| Name | passt zu | Familie | Kurz |
|---|---|---|---|
| Klassisch | beide | – | Lob, dann die Punkte nummeriert, dann ein Ausblick |
| Am Papier entlang | beide | – | Stärken und Schwächen in der Reihenfolge des Papiers |
| Roter Faden | Überarbeiten | – | ein Leitthema, an dem alle Punkte hängen |
| Leitfragen | Überarbeiten | – | jeder Punkt als Frage an die Delegation |
| Kurz und herzlich | Akzeptiert | – | knapper Glückwunsch, Lob und Anregungen als Fließtext |
| Vom Gelungenen aus | beide | – | jeder Punkt geht von einer Stelle aus, an der das Papier es schon richtig macht |
| Werkstatt | Überarbeiten | – | an ein oder zwei Sätzen zeigen, wie eine Überarbeitung aussehen kann |
| Konferenzblick | beide | Szene | eine kleine Szene aus der Debatte, aus der sich die Punkte ergeben |
| Kabinettssitzung | beide | Szene | die Regierung liest das Papier vor der Abreise und fragt nach |
| Briefingmappe | beide | Szene | auf dem Flug zum Tagungsort ist das Papier die einzige Unterlage |
| Eröffnungsrede | beide | Szene | 90 Sekunden Redezeit: welche Sätze aus dem Papier trägt die Delegation vor? |
| Ein Jahr später | beide | Szene | die Resolution ist beschlossen; was passiert jetzt wirklich? |
| Blick der Gegenseite | beide | Szene | eine Delegation mit anderer Position liest das Papier und sucht Angriffsflächen |

### Einstiege

| Name | passt zu | Familie | Kurz |
|---|---|---|---|
| mit Dank beginnen | beide | – | Dank für das Papier, mit einem konkreten Detail |
| mit der stärksten Stelle beginnen | beide | – | gleich mit dem besten Satz oder der besten Idee anfangen |
| mit der Rolle des Landes beginnen | beide | – | was das Land in diesem Thema ausmacht und dass das Papier es zeigt (oder zeigen sollte) |
| mit dem Ziel der Konferenz beginnen | beide | – | wofür das Papier im Gremium gebraucht wird |
| mit dem Ergebnis beginnen | beide | – | gleich sagen: angenommen bzw. eine Überarbeitung ist nötig |
| mit einer Frage beginnen | beide | – | eine echte Frage, die das Papier aufwirft und die der Text beantwortet |
| mit dem Leseeindruck beginnen | beide | – | was beim ersten Lesen hängen bleibt, in einem ehrlichen Satz |
| in der Kaffeepause beginnen | beide | Szene | eine andere Delegation spricht Sie auf dem Flur an und sucht Partnerländer |
| mit der Pressekonferenz beginnen | beide | Szene | jemand von der Presse fragt, was Ihr Land hier erreichen will – in einem Satz |

### Schlüsse

| Name | passt zu | Familie | Kurz |
|---|---|---|---|
| Vorfreude auf die neue Version | Überarbeiten | – | freundlich, ohne die abgenutzte Wendung unten |
| Blick auf die Debatte | beide | – | wie das Papier (überarbeitet) in der Debatte trägt |
| Ermutigung mit Bezug auf eine Stärke | beide | – | an eine konkrete Stärke aus dem Papier anknüpfen |
| der wichtigste nächste Schritt | Überarbeiten | – | den einen Punkt nennen, mit dem die Delegation anfangen sollte |
| Glückwunsch und Vorfreude auf die Konferenz | Akzeptiert | – | herzlich, mit Bezug auf das Thema |
| eine Frage zum Weiterdenken | beide | – | eine offene Frage für die Vorbereitung, dann die Ermutigung |
| ein Tipp für die Vorbereitung | beide | – | ein praktischer Rat jenseits des Papiers (Rede üben, Partnerländer ansprechen) |
| zurück zur Szene | beide | Szene | die Anfangsszene noch einmal aufgreifen, diesmal mit gutem Ausgang |

Der Einstieg betrifft den ersten Satz nach der Anrede, der Schluss den letzten Satz. Bringt
die Form selbst einen Anfang mit (Szenen, z. B. Konferenzblick), steht der gezogene
Einstieg davor und bleibt kurz.

Unabhängig von der Form gilt der wertschätzende Rahmen (feedback-vorlage.md, „Feste
Regeln“): **Dank im ersten Absatz** und ein **ermutigender Schluss** („auf einem guten
Weg“), bei guten, angenommenen Positionspapieren mit Vorfreude auf Debatte und
Arbeitspapier. Ist der Einstieg nicht „mit Dank beginnen“, kommt der Dank im zweiten oder
dritten Satz; der gezogene Schluss wird so formuliert, dass er die Ermutigung trägt.

## Szenen

Szenen machen anschaulich, wofür das Papier auf der Konferenz gebraucht wird. Sie
passen aber nicht zum Stil jeder korrigierenden Person: Ob sie erwünscht sind, wird einmal
pro Sitzung geklärt (SKILL.md, Schritt 0). Wenn nicht, zieht das Skript mit `--ohne-szenen`
keine Form, keinen Einstieg und keinen Schluss der Familie Szene. Auch wenn sie erwünscht
sind, nutzen sie sich schnell ab, deshalb zieht das Skript sie sparsam:

- Erst wird die Familie gezogen (Szene oder nicht, je zur Hälfte), dann die Form darin.
- War die Form beim vorigen Papier eine Szene (`--zuletzt`), kommt diesmal keine.
  Im Schnitt ist so etwa jedes dritte Feedback eine Szene, nie zwei hintereinander.
- Ist die Form eine Szene, kommt kein Szenen-Einstieg dazu (keine zwei Szenen in einem Text).
- „zurück zur Szene“ gibt es nur, wenn Form oder Einstieg eine Szene sind.

Für jede Szene gilt:

- **Kurz:** 2–3 Sätze, dann geht es um das Papier. Die Szene ist der Anlass, nicht der Inhalt.
- **Sie-Perspektive:** „Sie sitzen …“, „Ihre Delegation wird gefragt …“.
- **Rollen statt Namen, geschlechtsneutral:** „Ihr Außenministerium“, „Ihre Regierung“,
  „jemand von der Presse“, „die Delegation Brasiliens“ (feedback-vorlage.md,
  „Geschlechtsneutral formulieren“). Nie echte Personen beim Namen, nie erfundene Zitate
  aus echter Politik.
- **Keine erfundenen Fakten.** Was die Regierung will, wie das Land abgestimmt hat, wer
  verbündet ist: nur, was im Papier oder im Gremientext steht. Sonst als Frage („Was würde
  Ihre Regierung antworten?“).
- **Andere Delegationen** nur nennen, wenn sie im Gremium vertreten sind; im Zweifel „eine
  andere Delegation“.
- **Freundlich, nie bedrohlich:** Niemand wird in der Szene bloßgestellt. Die Szene zeigt
  eine Frage, die kommen wird, und das Feedback hilft, sie zu beantworten.
- **Ein Bild, nicht mehrere:** Die Szene vom Anfang wird nicht in jedem Absatz neu
  ausgemalt. Ein Rückgriff am Ende ist gut („zurück zur Szene“), sonst reicht der Anfang.
- **Ort nach Gremium**, wenn er vorkommt: aus dem Gremientext, sonst der übliche Sitz:

  | Gremium | Ort |
  |---|---|
  | Generalversammlung und ihre Hauptausschüsse, Sicherheitsrat, ECOSOC | New York |
  | Menschenrechtsrat, WHO, ILO, UNHCR | Genf |
  | UNEP, UN-Habitat | Nairobi |
  | UNODC, IAEO, UNIDO | Wien |
  | UNESCO | Paris |
  | FAO, WFP, IFAD | Rom |

  Bei anderen Gremien oder im Zweifel ohne Ort („auf dem Weg zur Sitzung“). „Generaldebatte“
  nur bei der Generalversammlung.

## Die Formen

### Klassisch

Das bekannte Muster: erst Lob, dann die Punkte nummeriert und fett, dann ein Ausblick.
Übersichtlich, aber leicht schematisch. Am besten nur, wenn das Skript sie zieht.

- passt: immer, besonders bei vielen gleich gewichtigen, unabhängigen Punkten
- passt nicht: zweimal hintereinander

Gerüst:
- Einstieg, Lob mit Zitat
- Überleitung zu den Punkten (Klassifikation klar)
- **1.** / **2.** / **3.**: Zitat, Warum, Vorschlag
- Schluss

Ein ausführliches Beispiel steht in [feedback-vorlage.md](feedback-vorlage.md).

### Konferenzblick

Der Text beginnt mit einer kurzen Szene aus der Sitzung: Jemand im Gremium fragt nach, eine
andere Delegation widerspricht. Die Kernpunkte ergeben sich aus dieser Debatte. Die Szene
bleibt kurz (2–3 Sätze) und beschreibt Fragen, die zum Papier gehören. Es gelten die Regeln
unter „Szenen“.

- passt: wenn die Punkte sich um Verhandelbarkeit drehen (Maßnahmen zu vage, Position unklar,
  Diskussionspunkt fehlt); bei Akzeptiert als Ausblick auf die Debatte
- passt nicht: bei reinen Formfehlern (Länge, Zusammenfassung, Absatzanfänge)

Gerüst:
- Szene: Ihre Delegation spricht, jemand stellt eine Rückfrage
- daraus Punkt für Punkt: was im Papier steht (Zitat), warum die Frage kommt, was hilft
- Lob passt dazu, wo das Papier in der Szene schon gut trägt
- Klassifikation klar aussprechen, Schluss

Beispielabsatz:
> Stellen Sie sich die erste Sitzung vor: Sie stellen Ihre Position vor, und die Delegation
> Brasiliens fragt, wie viel Geld Ihr Land beisteuern würde. Im Papier steht dazu bisher nur
> ein Satz:

### Am Papier entlang

Der Text geht das Papier in seiner eigenen Reihenfolge durch, Abschnitt für Abschnitt. Lob
und Kritik stehen dort, wo die Stelle im Papier ist. Abschnitte ohne Anmerkung werden
übersprungen, nicht pflichtschuldig gelobt.

- passt: bei langen Papieren und bei Arbeitspapieren (Präambel, operativer Teil);
  wenn die Punkte über das Papier verteilt sind
- passt nicht: wenn alle Punkte an einer Stelle hängen oder es um fehlende Inhalte geht

Gerüst:
- Einstieg, Klassifikation in einem Satz
- „Zu Beginn …“ / „Im Abschnitt zu …“ / „Im operativen Teil …“: je Lob oder Punkt mit Zitat
- fehlende Inhalte an der Stelle nennen, wo sie hingehören
- Schluss

Beispielabsatz:
> Ihre Einleitung führt gut ins Thema ein. Im Abschnitt zur Haltung Ihres Landes wird es
> dann knapp. Dort steht nur:

### Roter Faden

Ein Leitthema hält den Text zusammen, z. B. „vom Allgemeinen zum Konkreten“, „von der
Beschreibung zur Forderung“ oder „aus der Sicht Ihres Landes“. Jeder Kernpunkt ist ein
Beispiel für dieses Thema. Das Thema wird einmal benannt, nicht in jedem Absatz wiederholt.

- passt: Überarbeiten, wenn die Punkte eine gemeinsame Ursache haben
- passt nicht: wenn die Punkte nichts miteinander zu tun haben (dann nicht erzwingen)

Gerüst:
- Lob, dann das Leitthema in einem Satz
- Punkt für Punkt als Fließtext: Zitat, Warum (bezogen aufs Thema), Vorschlag
- Klassifikation klar, Schluss knüpft ans Thema an

Beispielabsatz:
> Ihr Papier beschreibt die Lage sehr genau. Was ihm noch fehlt, ist der Schritt von der
> Beschreibung zur Forderung. Das zeigt sich an drei Stellen.

### Leitfragen

Jeder Kernpunkt wird zu einer Frage, die sich die Delegation beim Überarbeiten stellen kann.
Unter der Frage stehen Zitat, Warum und ein Vorschlag. Die Fragen sind echt und konkret, keine
rhetorischen Fragen mit versteckter Rüge.

- passt: Überarbeiten, besonders wenn es um Inhalt und Position geht
- passt nicht: bei Akzeptiert; bei reinen Formfehlern (da wäre eine Frage gekünstelt)

Gerüst:
- Lob, Klassifikation, Überleitung („Drei Fragen helfen beim Überarbeiten.“)
- je Frage (gern fett, als eigene Zeile): Zitat, warum die Frage zählt, Vorschlag
- Schluss

Beispielabsatz:
> **Was genau soll die internationale Gemeinschaft tun?** Bisher schreiben Sie:

### Kurz und herzlich

Ein knapper, warmer Text ohne Gliederung: Glückwunsch, ein oder zwei konkrete Stärken, dann
die optionalen Wünsche als Anregungen für die Debatte. Bleibt eher am unteren Ende der Länge.

- passt: nur bei Akzeptiert
- passt nicht: wenn die optionalen Punkte zahlreich oder gewichtig sind (dann Am Papier entlang)

Gerüst:
- Glückwunsch zur Annahme und Dank, gleich am Anfang
- Lob mit Zitat
- „Für die Debatte …“: Anregungen im Fließtext, je mit Zitat oder Ort und kurzem Warum
- Schluss: Vorfreude auf die Debatte und, beim Positionspapier, auf ein Arbeitspapier

Beispielabsatz:
> Herzlichen Glückwunsch, Ihr Papier ist angenommen! Am meisten überzeugt uns Ihr Vorschlag
> zu den regionalen Schiedsstellen:

### Vom Gelungenen aus

Jeder Kernpunkt beginnt bei einer Stelle, an der das Papier schon zeigt, wie es geht: ein
konkreter Absatz, eine gute Begründung, eine messbare Forderung. Von dort aus geht der Text
zu der Stelle, an der genau das noch fehlt. Lob und Kritik sind so eng verbunden, und die
Delegation sieht, dass sie den Vorschlag selbst schon kann.

- passt: wenn das Papier in einem Teil gelingt, was ihm in einem anderen fehlt (konkret
  hier, vage dort; gut begründet hier, behauptet dort); bei Akzeptiert für die Anregungen
- passt nicht: wenn es keine solche Stelle gibt (dann wäre das Lob erzwungen) oder die
  Punkte Formfehler sind

Gerüst:
- Einstieg, Dank
- je Punkt: die gelungene Stelle (Zitat), dann die Stelle, wo es fehlt (Zitat), Warum,
  Vorschlag: „so wie dort“
- Klassifikation klar, Schluss

Beispielabsatz:
> Wie gut das gelingen kann, zeigt Ihr Absatz zur Wasserversorgung. Dort nennen Sie ein
> Ziel, eine Frist und wer zahlt:

### Werkstatt

Der Text nimmt sich ein oder zwei Sätze aus dem Papier vor und zeigt, wie eine überarbeitete
Fassung aussehen könnte. Die neue Fassung ist ausdrücklich ein Beispiel für die Richtung,
keine Formulierung zum Übernehmen, und sie erfindet keine Fakten: Wo Zahlen oder Namen
fehlen, stehen Platzhalter in eckigen Klammern („bis [Jahr]“). Die übrigen Kernpunkte
folgen kürzer im Fließtext.

- passt: Überarbeiten, wenn ein Punkt am konkreten Satz hängt (vage Forderungen, unklare
  operative Klauseln im Arbeitspapier, Absatzanfänge)
- passt nicht: wenn es um fehlende Inhalte oder die Gesamtausrichtung geht (dann gibt es
  keinen Satz zum Umbauen); bei Akzeptiert

Gerüst:
- Einstieg, Dank, Lob, Klassifikation
- „Zum Beispiel dieser Satz:“ Zitat, Warum, dann die mögliche Fassung als normaler
  Absatz (nie als Blockzitat, Blockzitate sind Stellen aus dem Papier), eingeleitet mit
  „etwa so:“ oder „in diese Richtung:“
- weitere Punkte kürzer: Zitat, Warum, Vorschlag
- Schluss

Beispielabsatz:
> Ein Satz wie dieser lässt sich in der Debatte kaum verhandeln:
>
> (Zitat)
>
> Mehr Gewicht bekommt er, wenn er sagt, wer was bis wann tut, etwa so: Die Mitgliedstaaten
> verpflichten sich, bis [Jahr] [Anteil] ihrer Haushalte an das Stromnetz anzuschließen.

### Kabinettssitzung

Bevor die Delegation abreist, liest die Regierung das Papier. Das Außenministerium (oder ein
anderes Ressort, je nach Thema) stellt Fragen: Wofür kämpfen wir dort? Wo können
wir nachgeben? Was haben wir schon unterschrieben? Die Kernpunkte sind die Antworten, die
das Papier noch schuldig bleibt. Bei Akzeptiert: Das Kabinett gibt grünes Licht, mit ein
oder zwei Wünschen für die Verhandlung.

- passt: Position unklar, Bedeutung des Themas für das Land fehlt, keine Prioritäten
  (Punkte zur Diskussion 1:1 abgearbeitet, typische-probleme.md), Interessen oder rote
  Linien fehlen; Positions- und Arbeitspapiere
- passt nicht: bei reinen Formfehlern; bei Nichtstaatlichen Akteuren (dann „die Leitung Ihrer Organisation“
  o. Ä. nur, wenn es wirklich passt, sonst neu ziehen)

Gerüst:
- Szene: Das Kabinett hat das Papier vor sich, eine Frage fällt
- Lob: was die Regierung im Papier schon gut wiederfindet (Zitat)
- je Punkt: die Frage aus dem Kabinett, die Stelle im Papier (Zitat), was fehlt, Vorschlag
- Klassifikation klar, Schluss

Beispielabsatz:
> Stellen Sie sich vor, Ihr Papier liegt vor der Abreise auf dem Kabinettstisch. Im
> Außenministerium liest man es und fragt: „Was ist uns hier am wichtigsten?“ Bisher fällt die
> Antwort schwer, denn alle Punkte stehen gleichberechtigt nebeneinander.

### Briefingmappe

Die Delegation sitzt im Flugzeug zum Tagungsort, und das Papier ist die einzige Unterlage in
der Mappe. Reicht es, um vor Ort auf Rückfragen zu antworten? Die Kernpunkte sind, was
noch in die Mappe gehört. Den Ort nach Gremium wählen (Abschnitt „Szenen“). Bei
Akzeptiert: Die Mappe ist gut gepackt, ein oder zwei Dinge kämen noch dazu.

- passt: inhaltlich flaches Papier (fehlende Fakten, Abkommen, Abstimmungsverhalten,
  bisherige Maßnahmen); dazu passt der Standardabsatz mit Recherchetipps
  (typische-probleme.md), der dann sagt, wo man das Fehlende findet
- passt nicht: wenn die Recherche gut ist und die Probleme bei Forderungen oder Form liegen

Gerüst:
- Szene: Flug zum Tagungsort, die Mappe auf dem Schoß
- Lob: was in der Mappe schon gut vorbereitet ist (Zitat)
- je Punkt: welche Rückfrage vor Ort kommt, was das Papier dazu sagt (Zitat oder „dazu
  steht noch nichts“), was in die Mappe gehört
- ggf. Standardabsatz Recherche, Klassifikation, Schluss

Beispielabsatz:
> Auf dem Flug nach Genf schlagen Sie noch einmal Ihre Mappe auf. Darin liegt Ihr Papier,
> und es beschreibt die Lage gut. Was aber, wenn jemand fragt, welche Abkommen Ihr Land
> zu diesem Thema schon unterzeichnet hat?

### Eröffnungsrede

Die Delegation hat in der ersten Sitzung 90 Sekunden Redezeit und soll ihre Position aus
dem Papier vortragen. Welche Sätze nimmt sie? Die Szene macht sichtbar, ob das Papier eine
klare Kernbotschaft hat, und sie ist die einzige Szene, die auch bei Formfehlern trägt
(Zusammenfassung fehlt, zu lang, Kernaussage versteckt).

- passt: fehlende Zusammenfassung oder Kernbotschaft, zu langes oder ausschweifendes Papier,
  Position erst am Ende; bei Akzeptiert: welche Sätze sich schon für die Rede eignen
- passt nicht: wenn die Probleme in Recherche oder Faktentreue liegen

Gerüst:
- Szene: Ihre Delegation bekommt das Wort, die Uhr läuft
- Lob: der Satz, der sich schon für die Rede eignet (Zitat)
- je Punkt: was in den 90 Sekunden fehlen würde oder untergeht (Zitat), Warum, Vorschlag
- Klassifikation klar, Schluss

Beispielabsatz:
> Der Vorsitz erteilt Ihnen das Wort, Sie haben 90 Sekunden. Dieser Satz aus Ihrem
> Papier würde sofort zeigen, wofür Ihr Land steht:

### Ein Jahr später

Die Szene springt nach vorn: Die Resolution ist beschlossen, ein Jahr ist vergangen. Was
hat sich im Land oder in der Region geändert? Wer hat gehandelt, wer hat bezahlt? Die
Kernpunkte zeigen, wo die Forderungen des Papiers noch nicht weit genug reichen, damit
etwas passiert. Die Szene ist ausdrücklich ein Gedankenspiel, keine Vorhersage.

- passt: vage oder nicht umsetzbare Maßnahmen, neuer Fonds ohne Finanzierung
  (typische-probleme.md), operative Klauseln im Arbeitspapier ohne Akteur, Frist oder
  Mittel; bei Akzeptiert: welche Forderung schon wirklich etwas bewegen würde
- passt nicht: bei reinen Formfehlern; wenn das Papier noch gar keine Forderungen hat (dann
  Leitfragen oder Roter Faden)

Gerüst:
- Szene: ein Jahr nach dem Beschluss, ein kurzer Blick auf die Lage
- Lob: die Forderung, die dann sichtbar gewirkt hätte (Zitat)
- je Punkt: die Forderung (Zitat), warum sich ohne Akteur, Frist oder Geld wenig ändert,
  Vorschlag
- Klassifikation klar, Schluss

Beispielabsatz:
> Ein Gedankenspiel: Ihre Forderung wird beschlossen, und ein Jahr später fragt jemand, was
> daraus geworden ist. Bei diesem Satz wäre die Antwort schwierig:

### Blick der Gegenseite

Eine Delegation mit gegensätzlicher Position bereitet sich vor und liest Ihr Papier. Wo
würde sie einhaken? Die Kernpunkte sind die Stellen, an denen ein Einwand leicht fällt:
eine Behauptung ohne Begründung, ein Widerspruch, eine Forderung, die den eigenen
Interessen des Landes zuwiderläuft. Sachlich bleiben: Die Gegenseite ist kein Feind,
sondern ein Prüfstein.

- passt: schwache oder fehlende Begründungen, Widersprüche im Papier, Position passt nicht
  zur Politik des Landes; bei Akzeptiert: wo das Papier schon gut gegen Einwände gewappnet
  ist und wo noch nicht
- passt nicht: bei Formfehlern; bei sehr unsicheren Delegationen, deren Papier viele
  Grundlagen vermissen lässt (dann wirkt die Szene entmutigend; Briefingmappe passt besser)

Gerüst:
- Szene: eine andere Delegation liest Ihr Papier (ohne echten Staat, wenn die Positionen
  im Gremium nicht klar sind)
- Lob: wo sie keinen Ansatzpunkt fände (Zitat)
- je Punkt: wo sie einhaken würde (Zitat), welcher Einwand käme, wie das Papier vorbeugt
- Klassifikation klar, Schluss

Beispielabsatz:
> Eine Delegation, die beim Thema Sanktionen anders denkt als Ihr Land, wird Ihr Papier
> genau lesen. An dieser Stelle hätte sie es leicht:

## Abgenutzte Wendungen

Diese Wendungen stammen aus dem alten Muster oder sind typische KI-Floskeln. Meide sie. Jede
höchstens **einmal pro Sitzung**, am besten gar nicht:

- „vielen Dank für Ihr Positionspapier!“ als erster Satz
- „Besonders gelungen finden wir …“
- „Damit zeigen Sie, dass Sie gut recherchiert haben.“
- „Damit Ihr Papier eine starke Grundlage für die Verhandlungen wird, …“
- „bitten wir Sie um drei Überarbeitungen“
- „Das ist ein guter Anfang, bleibt aber allgemein.“
- „Wir freuen uns auf Ihre überarbeitete Version!“
- „Insgesamt …“ / „Alles in allem …“ als Einleitung des Schlusses
- „Sie haben eine solide Grundlage geschaffen“, „wertvoller Beitrag“, „spannende Perspektive“
- „Es ist wichtig zu beachten, dass …“, „Nicht nur …, sondern auch …“ als Satzgerüst
- Dreierketten von Adjektiven („klar, präzise und überzeugend“)
- Vergleiche mit anderen Teilnehmenden („als eines der wenigen Papiere“, „anders als
  viele“) – nicht nur abgenutzt, sondern verboten (feedback-vorlage.md)
- „Stellen Sie sich vor …“ als Anfang jeder Szene – auch Szenen brauchen wechselnde
  Einstiege („Auf dem Flug nach …“, „Der Vorsitz erteilt Ihnen das Wort.“)
- ein Nutzen-Nachsatz bei jedem Kernpunkt („…, so haben Sie eine bessere
  Verhandlungsgrundlage“) – Motivation nur, wo sie gut passt (feedback-vorlage.md), und
  jedes Mal anders
- „Sie sind auf einem guten Weg“ wortgleich in jedem Text – den ermutigenden Schluss
  jedes Mal anders und mit Bezug aufs Papier formulieren

Auch eigene Wendungen nutzen sich ab: Hast du in der Sitzung einen Satzanfang schon benutzt,
nimm beim nächsten Papier einen anderen.

Allgemeine KI-Muster jenseits dieser Liste (Kontraste, wiederholende Schlusssätze,
Gedankenstriche, aufgeblähtes Lob) stehen im Skill humanizer-de
([../../humanizer-de/SKILL.md](../../humanizer-de/SKILL.md)).
