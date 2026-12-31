# Roadmap (Vorschlag)

1. **Daten (erledigt)** – Klassen zuordnen, Ungleichgewicht prüfen, nach Klassen geschichtet aufteilen. Ergebnis in `data/split.parquet`.
2. **Ausgabe** – „Katze“, „Sonstiges“ und je eine Klasse pro Hunderasse. Für „Hund“ die Rassewahrscheinlichkeiten summieren.
3. **Vergleich** – Eigenes CNN und vortrainiertes ResNet-18 mit denselben Bildern trainieren.
4. **Experiment** – CNN mit und ohne zufällige horizontale Spiegelung vergleichen. Modell und Konfidenzschwellen per Validierung wählen.
5. **Test** – Makro-F1 der drei Kategorien und Rassentrefferquote auf allen Hundebildern messen. Fehler und Grenzen im Tierheimalltag diskutieren.
