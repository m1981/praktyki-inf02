import os

# ==========================================
# KONFIGURACJA ŚCIEŻEK
# ==========================================
# Katalog, w którym znajdują się wygenerowane pliki .mmd (z poprzedniego skryptu)
INPUT_DIR = "detailed_sequence_output_final"

# Nazwa pliku wynikowego Markdown
OUTPUT_MD_FILE = "Wizualizacja_Sekwencji_Sieciowej.md"

# ==========================================
# GŁÓWNA LOGIKA
# ==========================================

def merge_mmd_to_markdown():
    # 1. Sprawdź, czy katalog wejściowy istnieje
    if not os.path.exists(INPUT_DIR):
        print(f"BŁĄD: Katalog '{INPUT_DIR}' nie istnieje.")
        print("Uruchom najpierw skrypt generujący pliki .mmd.")
        return

    # 2. Pobierz listę plików .mmd i posortuj je
    # Sortowanie jest kluczowe, żeby kroki były w dobrej kolejności (01, 02, 03...)
    files = [f for f in os.listdir(INPUT_DIR) if f.endswith(".mmd")]
    files.sort()

    if not files:
        print(f"BŁĄD: W katalogu '{INPUT_DIR}' nie znaleziono plików .mmd.")
        return

    print(f"Znaleziono {len(files)} plików .mmd. Rozpoczynam scalanie...")

    # 3. Otwórz plik wynikowy .md do zapisu
    with open(OUTPUT_MD_FILE, "w", encoding="utf-8") as md_file:
        # Dodaj główny tytuł dokumentu
        md_file.write("# Wizualizacja Sekwencji: Przepływ Pakietu w Sieci SOHO\n\n")
        md_file.write("Poniżej znajduje się sekwencja kroków pokazująca drogę pakietu od laptopa do serwera Google.\n\n")
        md_file.write("---\n\n")

        # 4. Iteruj po każdym pliku .mmd
        for filename in files:
            filepath = os.path.join(INPUT_DIR, filename)
            
            # --- Tworzenie ładnego nagłówka z nazwy pliku ---
            # Np. zamienia "01_start_laptop.mmd" na "Krok 01: Start Laptop"
            readable_name = filename.replace(".mmd", "").replace("_", " ").title()
            header = f"### Krok {readable_name}\n\n"
            md_file.write(header)

            # --- Odczyt zawartości pliku .mmd ---
            with open(filepath, "r", encoding="utf-8") as f:
                mermaid_content = f.read()

            # --- Zapis bloku Mermaid do Markdown ---
            # Kluczowe są potrójne grawisy i słowo 'mermaid'
            md_file.write("```mermaid\n")
            md_file.write(mermaid_content)
            # Dodajemy nową linię na końcu bloku, żeby Markdown się nie zepsuł
            if not mermaid_content.endswith("\n"):
                md_file.write("\n")
            md_file.write("```\n\n")
            
            # Dodaj separator między diagramami
            md_file.write("---\n\n")
            
            print(f"[OK] Dodano: {filename}")

    print(f"\n--- SUKCES! ---")
    print(f"Utworzono plik: {OUTPUT_MD_FILE}")
    print("Otwórz go w edytorze obsługującym podgląd Mermaid (np. VS Code z rozszerzeniem, Obsidian, GitHub).")

if __name__ == "__main__":
    merge_mmd_to_markdown()
