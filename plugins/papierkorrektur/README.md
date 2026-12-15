# papierkorrektur

Skill für Claude, der MUN-Positions- und Arbeitspapiere aus dem
MUNIFY DELEGATOR über dessen MCP-Server (https://delegator.munify.cloud/mcp) liest, nach
festen Kriterien bewertet und Feedback für Vorsitzende schreibt, inklusive einer Empfehlung
(ACCEPTED oder CHANGES_REQUESTED). Unsichere Stellen sind im Doc per Kommentar markiert. Nach
dem Prüfen legt Claude auf Wunsch einen Korrekturentwurf mit Grußformel im DELEGATOR an;
abschicken tut die vorsitzende Person. Für KI freigegebene Textbausteine nutzt der Skill als
Grußformel („Signatur“/„Grußformel“) und als Vorlage für Standardabsätze. Aufruf zum Beispiel mit „Korrigier das nächste Positionspapier
im Menschenrechtsrat“ oder direkt über `/papierkorrektur:papierkorrektur`.

Dazu kommt der Skill `humanizer-de` (`/papierkorrektur:humanizer-de`): Er liest deutsche Texte
auf typische KI-Muster gegen und schreibt sie um, ohne den Inhalt zu ändern. Die Papierkorrektur
nutzt ihn für den Feedback-Text, er funktioniert aber auch für jeden anderen deutschen Text.

Installation in Claude Code:

```
/plugin marketplace add DeutscheModelUnitedNations/papierkorrektur-skill
/plugin install papierkorrektur@papierkorrektur
```

Voraussetzung: Anmeldung im DELEGATOR beim ersten Aufruf und freigeschaltete KI-Assistenten
für die Konferenz. Weitere Details im README des Repositorys.
