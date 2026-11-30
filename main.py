from pathlib import Path

import pandas as pd

from audio import create_audio, play_audio

# CSV с измислените оценки за упражнението:
# https://drive.google.com/file/d/1k76KkRz9iKRKrxuvGJ0Hk-kSg-smFhUf/view?usp=drivesdk

CSV_FILE = Path(__file__).with_name("ocenki.csv")
SUBJECTS = ["Математика", "БЕЛ", "Програмиране"]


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

    # 4. Подай имената от тези редове на create_audio() от audio.py.
    #    Пусни върнатия WAV файл с play_audio().
    top_names = top_students["Име"].tolist()
    wav_path = create_audio(top_names)
    play_audio(wav_path)


if __name__ == "__main__":
    main()