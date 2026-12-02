from pathlib import Path

import pandas as pd
from gtts import gTTS
from playsound3 import playsound


CSV_FILE = Path(__file__).with_name("ocenki.csv")
AUDIO_FILE = Path(__file__).with_name("top_students.mp3")
SUBJECTS = ["Математика", "БЕЛ", "Програмиране"]


def create_audio_gtts(names: list[str]) -> Path:
    if len(names) == 1:
        text = f"Ученикът с най-висок успех е {names[0]}."
    else:
        joined_names = ", ".join(names)
        text = f"Учениците с най-висок успех са: {joined_names}."

    tts = gTTS(text=text, lang="bg")
    tts.save(str(AUDIO_FILE))
    return AUDIO_FILE


def main():
    if not CSV_FILE.is_file():
        print("Свали ocenki.csv от връзката в main.py и го сложи до този файл.")
        return

    students = pd.read_csv(CSV_FILE, encoding="utf-8-sig")
    print(f"Заредени ученици: {len(students)}")

    # 1. Добави колона „Среден успех“. Трите оценки са на един ред.
    students["Среден успех"] = students[SUBJECTS].mean(axis=1)

    # 2. Покажи класа, името и средния успех на всеки ученик (с 2 знака след десетичната запетая).
    print("\n--- Среден успех на всички ученици ---")
    for _, row in students.iterrows():
        print(f"{row['Клас']} | {row['Име']} | {row['Среден успех']:.2f}")

    # 3. Намери най-високия успех. Кои редове имат точно тази стойност?
    max_grade = students["Среден успех"].max()
    top_students = students[students["Среден успех"] == max_grade]

    print(f"\nНай-висок среден успех: {max_grade:.2f}")
    print("Ученици с най-висок успех:")
    for _, row in top_students.iterrows():
        print(f"- {row['Клас']}: {row['Име']}")

    # 4. Генерирай MP3 с gTTS и го пусни.
    top_names = top_students["Име"].tolist()
    mp3_path = create_audio_gtts(top_names)
    playsound(str(mp3_path))


if __name__ == "__main__":
    main()
