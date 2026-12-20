import string
import os

# ==========================================
# 1. DEFINICJA SZABLONU MERMAID (POPRAWIONA SKŁADNIA)
# ==========================================
# Zmiany:
# - Wszystkie etykiety węzłów zamknięte w cudzysłowie "".
# - Węzeł decyzyjny {} używa encji HTML dla nawiasów i dwukropka,
#   ponieważ cudzysłów wewnątrz {} często nie działa.
# - Dodano klasę 'highlight' i placeholdery :::${H_...}
# ==========================================

mermaid_template_str = """
graph TD
    %% --- STYLE BAZOWE ---
    classDef subnet fill:#e1f5fe,stroke:#0288d1,stroke-width:2px,color:#01579b;
    classDef device fill:#ffffff,stroke:#333,stroke-width:1px;
    classDef router fill:#ffecb3,stroke:#ff6f00,stroke-width:2px;
    classDef internet fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,stroke-dasharray: 5 5;
    classDef decision fill:#fff9c4,stroke:#fbc02d,stroke-dasharray: 5 5;

    %% --- NOWY STYL PODŚWIETLENIA ---
    classDef highlight fill:#fff176,stroke:#f57f17,stroke-width:4px,stroke-dasharray: 0;

    %% --- ŚWIAT ZEWNĘTRZNY ---
    subgraph INTERNET ["☁️ INTERNET (Świat Zdalny)"]
        %% Użycie cudzysłowu dla bezpieczeństwa
        Google["Serwer Google<br>IP: 8.8.8.8"]:::device:::${H_GOOGLE}
    end

    %% --- NASZE BIURO ---
    subgraph SOHO_LAN ["🏢 BIURO SOHO (Sieć Lokalna: 10.10.10.0/24)"]
        
        %% Urządzenia w biurze (Cudzysłowy dodane)
        Laptop["💻 Laptop Pracownika<br>IP: 10.10.10.105<br>Maska: /24<br>Brama: .1"]:::device:::${H_LAPTOP}
        NAS["🗄️ Serwer NAS<br>IP: 10.10.10.30"]:::device:::${H_NAS}
        Switch["🔄 Switch L2<br>(Tylko MAC, nie widzi IP)"]:::device:::${H_SWITCH}
        
        %% Router - Brama (Cudzysłowy dodane)
        Router["🚪 Router Brama Domyślna<br>IP LAN: 10.10.10.1<br>IP WAN: Publiczny"]:::router:::${H_ROUTER}

        %% --- PROCES DECYZYJNY NA LAPTOPIE ---
        %% UWAGA: Węzły rombowe {} są bardzo wrażliwe.
        %% Używam encji HTML dla nawiasów () i dwukropka :
        Laptop --> Decision{"❓ DECYZJA ROUTINGOWA<br>Komputer sprawdza Maskę #40;Czy cel jest lokalny?#41;"}:::decision:::${H_DECISION}
        
        %% Ścieżka 1: Lokalna
        Decision -- "Cel: 10.10.10.30 (Lokalny)" --> PathLocal["Ścieżka Lokalna<br>Cel w tej samej podsieci"]:::device:::${H_PATHLOCAL}
        PathLocal -->|"1. ARP na MAC NAS-a<br>2. Wysyłka bezpośrednia"| Switch
        Switch -->|"Przekazanie ramki L2"| NAS

        %% Ścieżka 2: Zdalna
        Decision -- "Cel: 8.8.8.8 (Zdalny)" --> PathRemote["Ścieżka Zdalna<br>Cel poza podsiecią"]:::device:::${H_PATHREMOTE}
        PathRemote -->|"1. ARP na MAC Bramy<br>2. Wysyłka do Bramy"| Switch
        Switch -->|"Przekazanie ramki L2"| Router
    end

    %% Połączenie Routera z Internetem
    Router ==>|"Routing + NAT"| InternetConnection(("Łącze WAN")):::device:::${H_INTCONN}
    InternetConnection ==> Google

    %% Style dla subgraphów
    class SOHO_LAN subnet;
    class INTERNET internet;
"""

template = string.Template(mermaid_template_str)

# Lista wszystkich placeholderów
ALL_KEYS = [
    "H_LAPTOP", "H_NAS", "H_SWITCH", "H_ROUTER", "H_DECISION",
    "H_GOOGLE", "H_PATHLOCAL", "H_PATHREMOTE", "H_INTCONN"
]

# Funkcja pomocnicza (bez zmian)
def get_mapping(active_keys_list):
    mapping = {}
    for key in ALL_KEYS:
        if key in active_keys_list:
            mapping[key] = "highlight"
        else:
            mapping[key] = ""
    return mapping

# ==========================================
# 2. DEFINICJA KROKÓW SEKWCENCJI (Scenariusz Zdalny - bez zmian)
# ==========================================
steps = [
    {
        "name": "01_start_laptop",
        "mapping": get_mapping(["H_LAPTOP"])
    },
    {
        "name": "02_decyzja_maski",
        "mapping": get_mapping(["H_LAPTOP", "H_DECISION"])
    },
    {
        "name": "03_wybor_sciezki_zdalnej",
        "mapping": get_mapping(["H_DECISION", "H_PATHREMOTE"])
    },
    {
        "name": "04_wysylka_do_switcha",
        "mapping": get_mapping(["H_LAPTOP", "H_SWITCH"])
    },
    {
        "name": "05_switch_do_routera",
        "mapping": get_mapping(["H_SWITCH", "H_ROUTER"])
    },
    {
        "name": "06_router_na_zewnatrz",
        "mapping": get_mapping(["H_ROUTER", "H_INTCONN"])
    },
    {
        "name": "07_dotarcie_do_google",
        "mapping": get_mapping(["H_INTCONN", "H_GOOGLE"])
    },
]

# ==========================================
# 3. SILNIK GENERUJĄCY (bez zmian)
# ==========================================
output_dir = "detailed_sequence_output_fixed"
os.makedirs(output_dir, exist_ok=True)

print(f"--- Rozpoczynam generowanie {len(steps)} szczegółowych diagramów (wersja poprawiona) ---")

for step in steps:
    generated_code = template.substitute(step["mapping"])
    filename = os.path.join(output_dir, f"{step['name']}.mmd")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(generated_code)
    print(f"[OK] Wygenerowano: {filename}")

print(f"\n--- Zakończono. Pliki .mmd są w katalogu '{output_dir}' ---")
