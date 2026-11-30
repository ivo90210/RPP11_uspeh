"""Помощни функции за българска реч с eSpeak NG."""

import os
from pathlib import Path
import shutil
import subprocess
import sys


def create_audio(names):
    """Приема списък с имена, създава imenata.wav и връща пътя до него."""
    if not names:
        raise ValueError("Подай поне едно име.")

    engine = shutil.which("espeak-ng")
    if engine is None and sys.platform == "win32":
        for key in ("ProgramFiles", "ProgramFiles(x86)"):
            candidate = Path(os.environ.get(key, "")) / "eSpeak NG" / "espeak-ng.exe"
            if candidate.is_file():
                engine = str(candidate)
                break
    if engine is None:
        raise RuntimeError("Инсталирай eSpeak NG според указанията в README.md.")

    output = Path(__file__).with_name("imenata.wav")
    text = "Най-висок среден успех имат следните ученици. " + ". ".join(names) + "."
    subprocess.run(
        [engine, "-v", "bg", "-s", "145", "-b", "1", "-w", str(output), "--stdin"],
        input=text.encode("utf-8"),
        check=True,
    )
    return output


def play_audio(path):
    """Пуска създадения WAV файл на компютъра."""
    if sys.platform == "win32":
        import winsound

        winsound.PlaySound(str(path), winsound.SND_FILENAME)
    elif sys.platform == "darwin":
        subprocess.run(["afplay", str(path)], check=True)
    else:
        subprocess.run(["xdg-open", str(path)], check=True)
