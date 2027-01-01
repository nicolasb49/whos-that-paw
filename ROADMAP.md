# Roadmap (Vorschlag)

1. **Daten (erledigt)** – Klassen zuordnen, Ungleichgewicht prüfen, nach Klassen geschichtet aufteilen. Ergebnis in `data/split.parquet`.
2. **Gemeinsame Basis (erledigt)** – Bilder laden, Klassengewichte und Bewertung festlegen. Ausgänge sind „Katze“, „Sonstiges“ und je eine Klasse pro Hunderasse. Für „Hund“ die Rassewahrscheinlichkeiten summieren.
3. **Vergleich** – Eigenes CNN und vortrainiertes ResNet-18 mit denselben Bildern trainieren. Das CNN ist fertig (`nicolas_cnn.ipynb`), das ResNet-18 fehlt noch. Modell und Konfidenzschwellen mit dem Teil „Schwellen“ wählen.
4. **Experiment (erledigt)** – Augmentation, Dropout und Residual-Blöcke beim CNN auf der Validierung verglichen. Am besten sind volle Augmentation und Residual-Blöcke (`nicolas_cnn.ipynb`).
5. **Test** – Makro-F1 der drei Kategorien und Rassentrefferquote auf allen Hundebildern messen. Fehler und Grenzen im Tierheimalltag diskutieren.
