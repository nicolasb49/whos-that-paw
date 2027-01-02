# Who’s That Paw?

Fotos für das Tierheim als **Hund, Katze oder Sonstiges** einordnen, bei Hunden die Rasse vorschlagen.
Konfidenz je Vorhersage anzeigen und unsichere Fälle zur Prüfung markieren.

[Notebook](whos_that_paw.ipynb) · [Eigenes CNN](nicolas_cnn.ipynb) · [Roadmap](ROADMAP.md) · [Methoden, Codestil und Frameworks](METHODEN.md)

## Setup

Im Projektordner mit Python 3.13 und `curl` ausführen (macOS/Linux).

```sh
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python data/download.py
```

In VS Code `.venv` als Python-Interpreter und Jupyter-Kernel auswählen.
Der Download (8,41 GB) bleibt lokal unter `data/imagenet-100/`. Das Skript prüft alle 18 Parquet-Dateien per SHA-256.
Die gemeinsame Aufteilung in Training, Validierung, Schwellen und Test steht in `data/split.parquet`.
Beim ersten Lauf legt das Notebook die verkleinerten Bilder in `data/` ab (3,5 GB) und lädt die Gewichte des ResNet-18 herunter.
`nicolas_cnn.ipynb` lädt das beste CNN und die Ergebnisse aller Läufe aus `modelle/cnn/`. Zum Neutrainieren dort `TRAINIEREN = True` setzen (etwa vier Stunden auf einem Apple M3 Pro).

## Vorgaben

- [ImageNet-100](https://huggingface.co/datasets/clane9/imagenet-100) mit höchstens **30.000 gelabelten Trainingsbildern**. Weitere Trainingsbilder nur ohne Labels.
- Validierung und Test bleiben außerhalb von Training und Budget. Testdaten erst nach der Modellauswahl nutzen.
- Eigenes CNN mit Transfer Learning vergleichen und eine Verbesserung experimentell prüfen.
- **Bewertung** – Anwendung 40 %, Evaluation 10 %, Einzelgespräch 50 % (22. oder 25.01.2027).

## Abgabe bis 18.01.2027 über Moodle

- **Gemeinsames Notebook** – Entscheidungen begründen, Experimente und Ergebnisse ohne Neutraining nachvollziehbar machen. Teambeiträge, Quellen und KI-Hilfsmittel angeben.
- **`Team_X_Modelle.zip`** – Je Modell `model.pth`, `model.py` und `README.md` mit Schnittstelle, Ein-/Ausgabe, Klassenreihenfolge, Schwellen und Abhängigkeiten.
- **Inferenz** – Architektur, Laden der Gewichte, Vorverarbeitung und Vorhersage in `model.py` bündeln. Mit `model.eval()` ohne Notebook oder Training auf CPU und GPU testen.
