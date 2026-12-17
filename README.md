# Who’s That Paw?

Fotos für das Tierheim als **Hund, Katze oder Sonstiges** einordnen, bei Hunden die Rasse vorschlagen.
Konfidenz je Vorhersage anzeigen und unsichere Fälle zur Prüfung markieren.

## Vorgaben

- [ImageNet-100](https://huggingface.co/datasets/clane9/imagenet-100) mit höchstens **30.000 gelabelten Trainingsbildern**. Weitere Trainingsbilder nur ohne Labels.
- Validierung und Test bleiben außerhalb von Training und Budget. Testdaten erst nach der Modellauswahl nutzen.
- Eigenes CNN mit Transfer Learning vergleichen und eine Verbesserung experimentell prüfen.
- **Bewertung** – Anwendung 40 %, Evaluation 10 %, Einzelgespräch 50 % (22. oder 25.01.2027).

## Roadmap (Vorschlag)

1. **Daten** – Klassen zuordnen, Ungleichgewicht prüfen, nach Klassen geschichtet aufteilen.
2. **Ausgabe** – „Katze“, „Sonstiges“ und je eine Klasse pro Hunderasse. Für „Hund“ die Rassewahrscheinlichkeiten summieren.
3. **Vergleich** – Eigenes CNN und vortrainiertes ResNet-18 mit denselben Bildern trainieren.
4. **Experiment** – CNN mit und ohne zufällige horizontale Spiegelung vergleichen. Modell und Konfidenzschwellen per Validierung wählen.
5. **Test** – Makro-F1 der drei Kategorien und Rassentrefferquote auf allen Hundebildern messen. Fehler und Grenzen im Tierheimalltag diskutieren.

## Vorlesungsnotebooks

| VL | Methoden und Beispiele |
|---|---|
| 01 | MNIST, Bildtensoren, Batches, CPU/GPU |
| 02 | Neuronen, Aktivierungsfunktionen, MLP, Softmax |
| 03 | Kreuzentropie, Backpropagation, SGD und Adam, Overfitting und Dropout |
| 04 | Fashion-MNIST, Faltung, Max-Pooling, CNN im Vergleich zum MLP |
| 05 | CIFAR-10, Augmentation, BatchNorm, Lernratenpläne, Weight Decay |
| 06 | ResNet, Skip-Verbindungen, U-Net zur Segmentierung, IoU und Dice |
| 07 | EuroSAT, ResNet-18 als Merkmalsextraktor, Fine-Tuning, Konfusionsmatrix |

- **Code** – Python in Jupyter, kleine Funktionen, feste Seeds, `assert`-Tests und eigene Trainingsschleifen mit `train()` und `eval()`.
- **Bibliotheken** – NumPy für Grundlagen, PyTorch für Modelle, torchvision für Bildtransformationen und vortrainierte Netze, Matplotlib für Lernkurven, scikit-learn für klassische Klassifikatoren.

## Abgabe bis 18.01.2027 über Moodle

- **Gemeinsames Notebook** – Entscheidungen begründen, Experimente und Ergebnisse ohne Neutraining nachvollziehbar machen. Teambeiträge, Quellen und KI-Hilfsmittel angeben.
- **`Team_X_Modelle.zip`** – Je Modell `model.pth`, `model.py` und `README.md` mit Schnittstelle, Ein-/Ausgabe, Klassenreihenfolge, Schwellen und Abhängigkeiten.
- **Inferenz** – Architektur, Laden der Gewichte, Vorverarbeitung und Vorhersage in `model.py` bündeln. Mit `model.eval()` ohne Notebook oder Training auf CPU und GPU testen.
