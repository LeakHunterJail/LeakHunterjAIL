import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / "data" / "catalog.db"

RESOURCES = [
    # PS4 JAILBREAK
    {
        "id": "ps4-host",
        "section": "PS4 Jailbreak",
        "title": "PS4 Jailbreak Host",
        "platform": "PS4",
        "kind": "Jailbreak",
        "compatibility": "9.00–14.05; individual hardware caveats apply",
        "status": "Community project",
        "description": "WebKit and kernel jailbreak host with GoldHEN loading support.",
        "source": "X-F1REBALL-X",
        "url": "https://github.com/x-F1REBALL-x/ps4-jb",
        "notes": "Community-maintained host. Check the README for firmware and PS4 Pro limitations."
    },
    {
        "id": "goldhen",
        "section": "PS4 Jailbreak",
        "title": "GoldHEN",
        "platform": "PS4",
        "kind": "Homebrew Enabler",
        "compatibility": "Firmware-specific builds; check official releases",
        "status": "Upstream project",
        "description": "PS4 homebrew enabler with plugins, FTP, BIN loader, cheats and debug features.",
        "source": "GoldHEN",
        "url": "https://github.com/GoldHEN/GoldHEN",
        "notes": "Do not assume every GoldHEN build supports every firmware."
    },
    {
        "id": "nexhen-ps4",
        "section": "PS4 Jailbreak",
        "title": "nexHEN for PS4",
        "platform": "PS4",
        "kind": "Homebrew Enabler",
        "compatibility": "4.74–14.04",
        "status": "Upstream documentation",
        "description": "Alternative homebrew enabler with toolbox, plugins, payloads and game management.",
        "source": "ItsJokerZz",
        "url": "https://github.com/ItsJokerZz/nexHEN",
        "notes": "14.05 is outside the documented PS4 support range."
    },

    # PS5 JAILBREAK
    {
        "id": "elnino",
        "section": "PS5 Jailbreak",
        "title": "ElNino",
        "platform": "PS5",
        "kind": "Jailbreak",
        "compatibility": "14.00, 14.10, 14.20, 14.22, 14.23, 14.40, 14.42",
        "status": "Upstream source",
        "description": "PS5 WebKit and kernel exploit chain with firmware-specific support.",
        "source": "BreadJS",
        "url": "https://github.com/BreadJS/elnino",
        "notes": "Check the upstream README and releases before using. Compatibility does not imply stability."
    },
    {
        "id": "elnino-autoloader",
        "section": "PS5 Jailbreak",
        "title": "ElNino Offline Autoloader",
        "platform": "PS5",
        "kind": "Autoloader",
        "compatibility": "14.00–14.42 (listed versions)",
        "status": "Community fork",
        "description": "Offline homescreen autoloader built around the ElNino exploit.",
        "source": "eymenhuda",
        "url": "https://github.com/eymenhuda/elnino-autoloader",
        "notes": "This is a community fork, not the original ElNino repository."
    },
    {
        "id": "nexhen-ps5",
        "section": "PS5 Jailbreak",
        "title": "nexHEN",
        "platform": "PS5",
        "kind": "Homebrew Enabler",
        "compatibility": "14.00–14.42 in v1.50",
        "status": "Upstream release",
        "description": "Homebrew toolbox, plugins, payloads, cheats, patches and game management.",
        "source": "ItsJokerZz",
        "url": "https://github.com/ItsJokerZz/nexHEN/releases",
        "notes": "PS5 14.42 support is listed in v1.50. Requires a compatible exploit."
    },
    {
        "id": "kstuff",
        "section": "PS5 Jailbreak",
        "title": "kstuff-ng",
        "platform": "PS5",
        "kind": "System component",
        "compatibility": "14.xx builds; verify exact release",
        "status": "Development project",
        "description": "Kernel patching component used by parts of the PS5 homebrew ecosystem.",
        "source": "EchoStretch",
        "url": "https://github.com/EchoStretch/kstuff-ng",
        "notes": "Firmware-specific component. Do not mix builds or assume stability."
    },

    # SOFTWARE CENTER
    {
        "id": "payload-center",
        "section": "Software Center",
        "title": "PlayStation Payload Center",
        "platform": "PC",
        "kind": "Utility",
        "compatibility": "PS4 / PS5 payload workflows",
        "status": "Open source",
        "description": "Desktop payload catalogue, downloads, SHA-256 verification, queue and payload sending.",
        "source": "Pharaoh2k",
        "url": "https://github.com/Pharaoh2k/PlayStation-Payload-Center",
        "notes": "Independent companion application. Check its release requirements."
    },
    {
        "id": "openorbis",
        "section": "Software Center",
        "title": "OpenOrbis PS4 Toolchain",
        "platform": "PC",
        "kind": "Developer SDK",
        "compatibility": "PS4 homebrew development",
        "status": "Open source",
        "description": "Custom PS4 development toolchain with headers, libraries, tools and samples.",
        "source": "OpenOrbis",
        "url": "https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain",
        "notes": "Linux is supported. Follow the official setup documentation."
    },
    {
        "id": "ps5-sdk",
        "section": "Software Center",
        "title": "PS5 Payload SDK",
        "platform": "PC",
        "kind": "Developer SDK",
        "compatibility": "PS5 payload development",
        "status": "Open source",
        "description": "Development SDK for writing PS5 payloads using dynamic linking.",
        "source": "ps5-payload-dev",
        "url": "https://github.com/ps5-payload-dev/sdk",
        "notes": "Requires a compatible development environment and toolchain."
    },
    {
        "id": "git",
        "section": "Software Center",
        "title": "Git",
        "platform": "PC",
        "kind": "Development Utility",
        "compatibility": "Linux",
        "status": "Official",
        "description": "Version control for downloading and maintaining source repositories.",
        "source": "Git",
        "url": "https://git-scm.com/",
        "notes": "Installable through the Xubuntu package manager."
    },
    {
        "id": "python",
        "section": "Software Center",
        "title": "Python",
        "platform": "PC",
        "kind": "Development Utility",
        "compatibility": "Linux",
        "status": "Official",
        "description": "Programming language used by scripts, utilities and development tools.",
        "source": "Python",
        "url": "https://www.python.org/",
        "notes": "LeakHunterjAIL itself is developed with Python and PySide6."
    },

    # HOMEBREW STORE
    {
        "id": "apollo",
        "section": "Homebrew Store",
        "title": "Apollo Save Tool",
        "platform": "PS4",
        "kind": "Homebrew",
        "compatibility": "Jailbroken PS4; firmware-dependent environment",
        "status": "Open source",
        "description": "Save-game management, backup, patching, resigning and trophy utilities.",
        "source": "bucanero",
        "url": "https://github.com/bucanero/apollo-ps4",
        "notes": "Requires a homebrew-enabled console. Check official releases."
    },
    {
        "id": "itemzflow",
        "section": "Homebrew Store",
        "title": "Itemzflow",
        "platform": "PS4 / PS5",
        "kind": "Homebrew",
        "compatibility": "Console and HEN dependent",
        "status": "Open source",
        "description": "Game manager and alternative home menu project.",
        "source": "LightningMods",
        "url": "https://github.com/LightningMods/itemzflow",
        "notes": "PS5 support depends on the appropriate environment and release. Verify before installing."
    },
    {
        "id": "goldhen",
        "section": "Homebrew Store",
        "title": "GoldHEN",
        "platform": "PS4",
        "kind": "Homebrew Enabler",
        "compatibility": "Firmware-specific",
        "status": "Upstream project",
        "description": "Homebrew enabler, plugin support, FTP and debugging features.",
        "source": "GoldHEN",
        "url": "https://github.com/GoldHEN/GoldHEN",
        "notes": "Use the official project for release information."
    },
    {
        "id": "nexhen-app",
        "section": "Homebrew Store",
        "title": "nexHEN Toolbox",
        "platform": "PS4 / PS5",
        "kind": "Homebrew Enabler",
        "compatibility": "Platform and firmware dependent",
        "status": "Upstream project",
        "description": "Native toolbox for payloads, plugins, patches, cheats and management.",
        "source": "ItsJokerZz",
        "url": "https://github.com/ItsJokerZz/nexHEN",
        "notes": "Check the platform-specific firmware support before using."
    },

    {
        "id": "jobeeslair",
        "section": "Homebrew Store",
        "title": "Jobee'sLair",
        "platform": "PS4 / PS5",
        "kind": "Homebrew Store",
        "compatibility": "Console and firmware dependent",
        "status": "Official project",
        "description": "PlayStation storefront with a dedicated section for homebrew applications, emulators and tools.",
        "source": "JVK3R",
        "url": "https://jobees.org/",
        "notes": "Official website for both console versions. The store also includes a game catalogue; use only content you own or are authorized to download."
    },
    {
        "id": "prosperostore",
        "section": "Homebrew Store",
        "title": "ProsperoStore",
        "platform": "PS5",
        "kind": "Homebrew Store",
        "compatibility": "PS5 jailbreak environment; firmware dependent",
        "status": "Official project",
        "description": "Native PS5 homebrew app store for browsing, installing, updating and removing community applications.",
        "source": "darkxex",
        "url": "https://github.com/darkxex/ProsperoStore",
        "notes": "Official source repository. Uses the ProsperoStore community catalogue; check the README for firmware and environment requirements."
    },

    {
        'id': 'null-store',
        'section': 'Homebrew Store',
        'title': 'NULL Store',
        'platform': 'PS4',
        'kind': 'Storefront / Download Manager',
        'compatibility': 'PS4 HEN-enabled; check firmware compatibility',
        'status': 'Open source',
        'description': 'PS4 catalogue and BitTorrent download manager with PKG installation support.',
        'source': 'lastrowcritic',
        'url': 'https://github.com/lastrowcritic/null-store-ps4/releases',
        'notes': 'Official releases. Catalogue includes third-party listings; only download content you own or are authorized to use.',
    },
    {
        'id': 'gamebato',
        'section': 'Homebrew Store',
        'title': 'GameBato',
        'platform': 'PS4',
        'kind': 'Storefront',
        'compatibility': 'PS4 jailbreak; firmware dependent',
        'status': 'Official website',
        'description': 'PS4 storefront application with game catalogue, updates and DLC listings.',
        'source': 'GameBato',
        'url': 'https://www.gamebatoapp.ir/home/en/',
        'notes': 'Official information and installation page. Use only downloads you own or are authorized to access.',
    },
    {
        'id': 'overdrive',
        'section': 'Homebrew Store',
        'title': 'Overdrive',
        'platform': 'PS5',
        'kind': 'Storefront',
        'compatibility': 'PS5 jailbreak and ShadowMount+; firmware dependent',
        'status': 'Community-maintained fork',
        'description': 'PS5 storefront project restored as an open-source community fork.',
        'source': 'FermataRest',
        'url': 'https://github.com/FermataRest/over-drive',
        'notes': 'The original project was shut down. This is a community fork, not the original repository. Check its README and releases before use.',
    },
    {
        'id': 'blackbox',
        'section': 'Homebrew Store',
        'title': 'BlackBox',
        'platform': 'PS5',
        'kind': 'Storefront',
        'compatibility': 'PS5 jailbreak; ShadowMount; firmware dependent',
        'status': 'Developer website',
        'description': 'PS5 storefront and download manager with a catalogue interface.',
        'source': 'D3ATHLY',
        'url': 'https://d3athly.github.io/',
        'notes': 'Developer website. Source and releases: https://github.com/D3ATHLY/blackbox. Check compatibility and licensing information.',
    },

    # WRITTEN TUTORIALS
    {
        "id": "guide-ps4",
        "section": "Tutorials",
        "title": "PS4 Jailbreak Documentation",
        "platform": "PS4",
        "kind": "Written Guide",
        "compatibility": "Firmware-specific",
        "status": "Community documentation",
        "description": "Project documentation, supported firmware information and usage notes.",
        "source": "PS4 jailbreak host",
        "url": "https://github.com/x-F1REBALL-X/ps4-jb",
        "notes": "Read the README and release notes for your exact console model."
    },
    {
        "id": "guide-ps5",
        "section": "Tutorials",
        "title": "PS5 ElNino Documentation",
        "platform": "PS5",
        "kind": "Written Guide",
        "compatibility": "14.xx",
        "status": "Upstream documentation",
        "description": "Exploit source, firmware implementation and project documentation.",
        "source": "BreadJS",
        "url": "https://github.com/BreadJS/elnino",
        "notes": "Check the upstream repository for current instructions and known issues."
    },
    {
        "id": "guide-nexhen",
        "section": "Tutorials",
        "title": "nexHEN Documentation",
        "platform": "PS4 / PS5",
        "kind": "Written Guide",
        "compatibility": "Platform-specific",
        "status": "Upstream documentation",
        "description": "Features, configuration, troubleshooting and building documentation.",
        "source": "ItsJokerZz",
        "url": "https://github.com/ItsJokerZz/nexHEN",
        "notes": "Read the firmware table before choosing a build."
    },
    {
        "id": "guide-openorbis",
        "section": "Tutorials",
        "title": "PS4 Homebrew Development Guide",
        "platform": "PC / PS4",
        "kind": "Developer Guide",
        "compatibility": "PS4 development",
        "status": "Upstream documentation",
        "description": "Toolchain installation, samples, project structure and development documentation.",
        "source": "OpenOrbis",
        "url": "https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain",
        "notes": "Designed for developers creating their own homebrew."
    },
    {
        "id": "guide-sdk",
        "section": "Tutorials",
        "title": "PS5 Payload Development Guide",
        "platform": "PC / PS5",
        "kind": "Developer Guide",
        "compatibility": "PS5 development",
        "status": "Upstream documentation",
        "description": "SDK requirements, supported loaders and development examples.",
        "source": "ps5-payload-dev",
        "url": "https://github.com/ps5-payload-dev/sdk",
        "notes": "Follow the SDK README and build requirements."
    },

    # DOWNLOADS
    {
        "id": "download-ps4",
        "section": "Downloads",
        "title": "PS4 Jailbreak Releases",
        "platform": "PS4",
        "kind": "Download Source",
        "compatibility": "Check individual releases",
        "status": "Community source",
        "description": "Browse available PS4 host and jailbreak project files.",
        "source": "X-F1REBALL-X",
        "url": "https://github.com/x-F1REBALL-X/ps4-jb/releases",
        "notes": "Check release assets and compatibility before downloading."
    },
    {
        "id": "download-ps5",
        "section": "Downloads",
        "title": "PS5 ElNino Releases",
        "platform": "PS5",
        "kind": "Download Source",
        "compatibility": "14.00–14.42 listed versions",
        "status": "Upstream source",
        "description": "Browse the official ElNino project and available releases.",
        "source": "BreadJS",
        "url": "https://github.com/BreadJS/elnino/releases",
        "notes": "Use the release assets and instructions from the upstream project."
    },
    {
        "id": "download-nexhen",
        "section": "Downloads",
        "title": "nexHEN Releases",
        "platform": "PS4 / PS5",
        "kind": "Download Source",
        "compatibility": "Read platform-specific release notes",
        "status": "Upstream source",
        "description": "Official nexHEN release downloads and changelogs.",
        "source": "ItsJokerZz",
        "url": "https://github.com/ItsJokerZz/nexHEN/releases",
        "notes": "Do not use a PS4 build on PS5 or vice versa."
    },
    {
        "id": "download-payload-center",
        "section": "Downloads",
        "title": "PlayStation Payload Center Releases",
        "platform": "PC",
        "kind": "Download Source",
        "compatibility": "Linux / Windows / macOS",
        "status": "Upstream source",
        "description": "Desktop utility releases for browsing, verifying and sending payloads.",
        "source": "Pharaoh2k",
        "url": "https://github.com/Pharaoh2k/PlayStation-Payload-Center/releases",
        "notes": "Choose the correct build for your computer."
    },

    # FIRMWARE DATABASE
    {
        "id": "fw-ps4",
        "section": "Firmware Database",
        "title": "PS4 Firmware 14.05",
        "platform": "PS4",
        "kind": "Firmware Record",
        "compatibility": "14.05",
        "status": "Separate PS4 firmware track",
        "description": "PS4 jailbreak research and host compatibility for firmware 14.05.",
        "source": "PS4 jailbreak host",
        "url": "https://github.com/x-F1REBALL-X/ps4-jb",
        "notes": "PS4 14.42 is not a valid target in this catalogue. Check console model-specific caveats."
    },
    {
        "id": "fw-ps5",
        "section": "Firmware Database",
        "title": "PS5 Firmware 14.42",
        "platform": "PS5",
        "kind": "Firmware Record",
        "compatibility": "14.42",
        "status": "Listed by ElNino and nexHEN v1.50",
        "description": "PS5 firmware 14.42 exploit and homebrew compatibility reference.",
        "source": "BreadJS / ItsJokerZz",
        "url": "https://github.com/BreadJS/elnino",
        "notes": "New support does not guarantee stability. Check current reports and release notes."
    },
]


def initialize_catalog():
    DB.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB) as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS resources (
                id TEXT PRIMARY KEY,
                section TEXT NOT NULL,
                title TEXT NOT NULL,
                platform TEXT,
                kind TEXT,
                compatibility TEXT,
                status TEXT,
                description TEXT,
                source TEXT,
                url TEXT,
                notes TEXT
            )
        """)

        con.executemany("""
            INSERT OR REPLACE INTO resources
            (id, section, title, platform, kind, compatibility,
             status, description, source, url, notes)
            VALUES
            (:id, :section, :title, :platform, :kind, :compatibility,
             :status, :description, :source, :url, :notes)
        """, RESOURCES)


def get_resources(section):
    with sqlite3.connect(DB) as con:
        con.row_factory = sqlite3.Row
        rows = con.execute(
            "SELECT * FROM resources WHERE section=? ORDER BY title",
            (section,)
        ).fetchall()

    return [dict(row) for row in rows]
