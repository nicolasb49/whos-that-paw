"""Lädt die 18 Originaldateien von ImageNet-100 und prüft ihre SHA-256-Werte."""

import hashlib
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DATASET = "clane9/imagenet-100"
REVISION = "0519dc2f402a3a18c6e57f7913db059215eee25b"
TARGET = Path(__file__).resolve().parent / "imagenet-100"
CURL = ["curl", "-fsSL", "--retry", "4", "--connect-timeout", "30"]


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download(info):
    name = info["rfilename"]
    path = TARGET / Path(name).name
    expected = info["lfs"]["sha256"]
    if path.exists() and sha256(path) == expected:
        print(f"Geprüft  {path.name}", flush=True)
        return

    url = f"https://huggingface.co/datasets/{DATASET}/resolve/{REVISION}/{name}"
    temp = path.with_name(path.name + ".part")
    subprocess.run([*CURL, "-C", "-", "-o", temp, url], check=True)
    if sha256(temp) != expected:
        temp.unlink()
        raise ValueError(f"Falsche Prüfsumme für {name}")
    temp.replace(path)
    print(f"Geladen und geprüft  {path.name}", flush=True)


def main():
    api = f"https://huggingface.co/api/datasets/{DATASET}/revision/{REVISION}?blobs=true"
    metadata = json.loads(subprocess.check_output([*CURL, api]))
    files = [f for f in metadata["siblings"] if f["rfilename"].endswith(".parquet")]
    expected = {f"data/train-{i:05d}-of-00017.parquet" for i in range(17)}
    expected.add("data/validation-00000-of-00001.parquet")
    if metadata["id"] != DATASET or metadata["sha"] != REVISION:
        raise ValueError("Unerwarteter Datensatz oder abweichende Version")
    if {f["rfilename"] for f in files} != expected:
        raise ValueError("Die Trainings- und Validierungsdateien stimmen nicht überein")
    TARGET.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(download, files))


if __name__ == "__main__":
    main()
