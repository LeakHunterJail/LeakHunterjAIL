import json
from pathlib import Path

SETTINGS_FILE = Path(__file__).resolve().parent.parent / "data" / "settings.json"

TRANSLATIONS = {
    "ro": {
        "GENERAL": "GENERAL",
        "PLAYSTATION": "PLAYSTATION",
        "LIBRARY": "BIBLIOTECĂ",
        "RESOURCES": "RESURSE",
        "SYSTEM": "SISTEM",
        "Dashboard": "Panou principal",
        "PS4 Jailbreak": "Jailbreak PS4",
        "PS5 Jailbreak": "Jailbreak PS5",
        "Software Center": "Centru software",
        "Homebrew Store": "Magazin Homebrew",
        "Tutorials": "Tutoriale",
        "Video Center": "Centru video",
        "Downloads": "Descărcări",
        "Firmware Database": "Bază de date firmware",
        "Settings": "Setări",
        "About": "Despre",
        "PLAYSTATION RESOURCE HUB": "CENTRU DE RESURSE PLAYSTATION",
        "●  APPLICATION ONLINE": "●  APLICAȚIE ONLINE",
        "Search applications, tutorials, tools...": "Caută aplicații, tutoriale, instrumente...",
        "Welcome to LeakHunterjAIL": "Bine ai venit la LeakHunterjAIL",
        "Everything you need for PlayStation jailbreak research, homebrew applications and development resources.": "Tot ce ai nevoie pentru cercetare jailbreak PlayStation, aplicații homebrew și resurse de dezvoltare.",
        "Explore Homebrew": "Explorează Homebrew",
        "PLATFORM OVERVIEW": "PREZENTARE PLATFORME",
        "PlayStation 4 resources": "Resurse PlayStation 4",
        "PlayStation 5 resources": "Resurse PlayStation 5",
        "Required PC utilities": "Utilitare PC necesare",
        "Applications and tools": "Aplicații și instrumente",
        "Open section →": "Deschide secțiunea →",
        "Firmware compatibility must be verified before using any tool.": "Compatibilitatea firmware trebuie verificată înainte de utilizarea oricărui instrument.",
        "Your central PlayStation homebrew dashboard.": "Panoul central pentru resurse PlayStation homebrew.",
        "Explore and manage": "Explorează și gestionează",
        "This section is ready for its content and database integration.": "Această secțiune este pregătită pentru conținut și integrarea bazei de date.",
        "Language": "Limbă",
        "Choose application language": "Alege limba aplicației",
        "English": "Engleză",
        "Romanian": "Română",
        "Application language": "Limba aplicației",
        "Language changes are applied immediately.": "Schimbările de limbă sunt aplicate imediat.",
        "Created by": "Creat de",
        "Version": "Versiune",
        "About LeakHunterjAIL": "Despre LeakHunterjAIL",
        "LeakHunterjAIL is a PlayStation resource hub for jailbreak research, homebrew applications, software and tutorials.": "LeakHunterjAIL este un centru de resurse PlayStation pentru cercetare jailbreak, aplicații homebrew, software și tutoriale.",
        "Credits": "Credite",
        "All trademarks and project names belong to their respective owners.": "Toate mărcile și denumirile proiectelor aparțin proprietarilor de drept.",
        "All categories": "Toate categoriile",
        "RESOURCES AVAILABLE": "RESURSE DISPONIBILE",
        "No resources match your search.": "Nu există resurse care să corespundă căutării.",
        "Compatibility: ": "Compatibilitate: ",
        "Source: ": "Sursă: ",
        "Open official source  ↗": "Deschide sursa oficială  ↗",
        "Copy link": "Copiază linkul",
    }
}


def translate(language, text):
    if language == "ro":
        return TRANSLATIONS["ro"].get(text, text)
    return text


def load_language():
    try:
        data = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
        return data.get("language", "en") if data.get("language") in ("en", "ro") else "en"
    except (OSError, ValueError, TypeError):
        return "en"


def save_language(language):
    SETTINGS_FILE.parent.mkdir(parents=True, exist_ok=True)
    SETTINGS_FILE.write_text(
        json.dumps({"language": language}, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )
