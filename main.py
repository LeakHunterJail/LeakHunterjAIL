import sys
import qtawesome as qta

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout,
    QVBoxLayout, QLabel, QPushButton, QFrame, QStackedWidget,
    QLineEdit, QComboBox, QGridLayout, QSizePolicy
)


from core.catalog import initialize_catalog
from ui.catalog_view import CatalogPage
from ui.video_center import VideoCenterPage
from core.i18n import load_language, save_language, translate


STYLE = """
QMainWindow, QWidget {
    background: #0c0b12;
    color: #eeeaf5;
    font-family: 'DejaVu Sans';
}

QFrame#Sidebar {
    background: #111019;
    border-right: 1px solid #252033;
}

QLabel#Brand {
    font-size: 22px;
    font-weight: bold;
    color: #ffffff;
}

QLabel#Subtitle {
    color: #a78bfa;
    font-size: 9px;
    letter-spacing: 2px;
}

QPushButton#NavButton {
    background: transparent;
    color: #aaa5b8;
    border: none;
    border-radius: 8px;
    text-align: left;
    padding: 12px;
    font-size: 12px;
}

QPushButton#NavButton:hover {
    background: #211b32;
    color: white;
}

QPushButton#NavButton:checked {
    background: #302047;
    color: #c4a5ff;
    border-left: 3px solid #a78bfa;
}

QLabel#PageTitle {
    font-size: 26px;
    font-weight: bold;
    color: white;
}

QLabel#Muted {
    color: #9993aa;
    font-size: 12px;
}

QFrame#Hero {
    background: #191326;
    border: 1px solid #38264e;
    border-radius: 14px;
}

QFrame#Card {
    background: #15131e;
    border: 1px solid #292438;
    border-radius: 12px;
}

QFrame#Card:hover {
    border: 1px solid #8251c9;
}

QLineEdit, QComboBox {
    background: #171520;
    border: 1px solid #302b3e;
    border-radius: 8px;
    padding: 10px;
    color: white;
    selection-background-color: #8251c9;
}

QComboBox QAbstractItemView {
    background: #171520;
    color: white;
    selection-background-color: #8251c9;
}

QPushButton#Action {
    background: #8251c9;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 11px 16px;
    font-weight: bold;
}

QPushButton#Action:hover {
    background: #9867df;
}
"""


NAVIGATION = {
    "GENERAL": [
        ("Dashboard", "fa5s.home"),
    ],
    "PLAYSTATION": [
        ("PS4 Jailbreak", "fa5s.gamepad"),
        ("PS5 Jailbreak", "fa5s.gamepad"),
    ],
    "LIBRARY": [
        ("Software Center", "fa5s.box"),
        ("Homebrew Store", "fa5s.cubes"),
    ],
    "RESOURCES": [
        ("Tutorials", "fa5s.book-open"),
        ("Video Center", "fa5s.video"),
        ("Downloads", "fa5s.download"),
    ],
    "SYSTEM": [
        ("Firmware Database", "fa5s.database"),
        ("Settings", "fa5s.cog"),
        ("About", "fa5s.info-circle"),
    ],
}



def safe_icon(name, color="#a78bfa"):
    """Return an icon without crashing if an icon name is unavailable."""
    try:
        return qta.icon(name, color=color)
    except Exception as error:
        print(f"[ICON WARNING] {name}: {error}")
        from PySide6.QtGui import QIcon
        return QIcon()


class LeakHunter(QMainWindow):

    def __init__(self):
        super().__init__()

        self.language = load_language()
        self._translatable_widgets = []

        self.setWindowTitle("LeakHunterjAIL")
        self.resize(1350, 850)
        self.setMinimumSize(1000, 650)

        central = QWidget()
        self.setCentralWidget(central)

        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        self.stack = QStackedWidget()
        self.pages = {}
        self.nav_buttons = {}
        self.catalog_views = {}
        self.sidebar_labels = []

        self.create_sidebar(root)
        self.create_content(root)
        self.create_pages()
        self.apply_language()

        self.show_page("Dashboard")

    def create_sidebar(self, root):

        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(235)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(16, 25, 16, 20)
        layout.setSpacing(5)

        brand = QLabel("LeakHunterjAIL")
        brand.setObjectName("Brand")

        subtitle = QLabel("PLAYSTATION RESOURCE HUB")
        subtitle.setObjectName("Subtitle")

        layout.addWidget(brand)
        layout.addWidget(subtitle)
        layout.addSpacing(25)

        for section, items in NAVIGATION.items():

            label = QLabel(translate(self.language, section))
            label.setProperty("translation_key", section)
            self.sidebar_labels.append(label)
            label.setObjectName("Muted")
            label.setStyleSheet(
                "font-size:9px;font-weight:bold;padding:10px;"
            )
            layout.addWidget(label)

            for name, icon_name in items:

                button = QPushButton("   " + translate(self.language, name))
                button.setProperty("navigation_key", name)
                button.setObjectName("NavButton")
                button.setIcon(safe_icon(icon_name, color="#a78bfa"))
                button.setCheckable(True)
                button.setCursor(Qt.CursorShape.PointingHandCursor)

                button.clicked.connect(
                    lambda checked=False, n=name: self.show_page(n)
                )

                layout.addWidget(button)
                self.nav_buttons[name] = button

        layout.addStretch()

        status = QLabel(translate(self.language, "●  APPLICATION ONLINE"))
        status.setStyleSheet(
            "color:#a78bfa;font-size:9px;font-weight:bold;"
        )
        layout.addWidget(status)

        version = QLabel("Version 0.2.0")
        version.setObjectName("Muted")
        layout.addWidget(version)

        root.addWidget(sidebar)

    def create_content(self, root):

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(28, 20, 28, 20)
        layout.setSpacing(15)

        topbar = QHBoxLayout()

        self.search = QLineEdit()
        self.search.setPlaceholderText(
            translate(self.language, "Search applications, tutorials, tools...")
        )
        self.search.setClearButtonEnabled(True)
        self.search.textChanged.connect(self.search_pages)

        self.search.setMaximumWidth(440)

        self.firmware = QComboBox()
        self.firmware.addItems([
            "PS5 • 14.42",
            "PS5 • All versions",
            "PS4 • 14.05",
            "PS4 • All versions"
        ])
        self.firmware.setMinimumWidth(180)
        self.firmware.currentTextChanged.connect(self.filter_catalogs)

        topbar.addWidget(self.search, 1)
        topbar.addWidget(self.firmware)

        layout.addLayout(topbar)
        layout.addWidget(self.stack, 1)

        root.addWidget(content, 1)

    def create_pages(self):

        names = [
            "Dashboard",
            "PS4 Jailbreak",
            "PS5 Jailbreak",
            "Software Center",
            "Homebrew Store",
            "Tutorials",
            "Video Center",
            "Downloads",
            "Firmware Database",
            "Settings",
            "About"
        ]

        for name in names:

            page = QWidget()
            layout = QVBoxLayout(page)
            layout.setContentsMargins(8, 15, 8, 10)
            layout.setSpacing(20)

            title = QLabel(translate(self.language, name))
            title.setProperty("page_key", name)
            title.setObjectName("PageTitle")
            layout.addWidget(title)

            description_text = (
                "Your central PlayStation homebrew dashboard."
                if name == "Dashboard"
                else f"Explore and manage {name.lower()} resources."
            )
            description = QLabel(translate(self.language, description_text))
            description.setProperty("description_key", description_text)
            description.setObjectName("Muted")
            layout.addWidget(description)

            if name == "Dashboard":
                self.create_dashboard(layout)
            elif name == "Video Center":
                self.video_center = VideoCenterPage()
                layout.addWidget(self.video_center, 1)
            elif name not in ("Settings", "About"):
                catalog = CatalogPage(name)
                catalog.set_firmware_filter(self.firmware.currentText())
                self.catalog_views[name] = catalog
                layout.addWidget(catalog, 1)
            else:
                self.create_placeholder(layout, name)

            layout.addStretch()

            self.pages[name] = page
            self.stack.addWidget(page)

    def create_dashboard(self, layout):

        hero = QFrame()
        hero.setObjectName("Hero")

        box = QVBoxLayout(hero)
        box.setContentsMargins(28, 25, 28, 25)
        box.setSpacing(12)

        heading = QLabel(translate(self.language, "Welcome to LeakHunterjAIL"))
        heading.setStyleSheet(
            "font-size:25px;font-weight:bold;color:white;"
        )

        dashboard_description = (
            "Everything you need for PlayStation jailbreak research, "
            "homebrew applications and development resources."
        )
        description = QLabel(translate(self.language, dashboard_description))
        description.setObjectName("Muted")
        description.setWordWrap(True)

        button = QPushButton(translate(self.language, "Explore Homebrew"))
        button.setObjectName("Action")
        button.setMaximumWidth(180)
        button.clicked.connect(
            lambda: self.show_page("Homebrew Store")
        )

        box.addWidget(heading)
        box.addWidget(description)
        box.addSpacing(8)
        box.addWidget(button)

        layout.addWidget(hero)

        section = QLabel(translate(self.language, "PLATFORM OVERVIEW"))
        section.setStyleSheet(
            "font-size:11px;font-weight:bold;color:#a78bfa;"
        )
        layout.addWidget(section)

        grid = QGridLayout()
        grid.setSpacing(15)

        cards = [
            ("PS4", "PlayStation 4 resources", "fa5s.gamepad"),
            ("PS5", "PlayStation 5 resources", "fa5s.gamepad"),
            ("Software", "Required PC utilities", "fa5s.box"),
            ("Homebrew", "Applications and tools", "fa5s.cubes"),
        ]

        destinations = [
            "PS4 Jailbreak",
            "PS5 Jailbreak",
            "Software Center",
            "Homebrew Store"
        ]

        for i, (name, description, icon_name) in enumerate(cards):

            card = QFrame()
            card.setObjectName("Card")
            card.setMinimumHeight(130)
            card.setCursor(Qt.CursorShape.PointingHandCursor)

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(18, 15, 18, 15)

            icon = QLabel()
            icon.setPixmap(
                safe_icon(icon_name, color="#a78bfa").pixmap(25, 25)
            )

            title = QLabel(name)
            title.setStyleSheet(
                "font-size:17px;font-weight:bold;color:white;"
            )

            desc = QLabel(translate(self.language, description))
            desc.setObjectName("Muted")

            card_layout.addWidget(icon)
            card_layout.addWidget(title)
            card_layout.addWidget(desc)

            button = QPushButton(translate(self.language, "Open section →"))
            button.setObjectName("Action")
            button.clicked.connect(
                lambda checked=False, n=destinations[i]: self.show_page(n)
            )

            card_layout.addWidget(button)
            grid.addWidget(card, i // 2, i % 2)

        layout.addLayout(grid)

        note = QLabel(translate(self.language, "Firmware compatibility must be verified before using any tool."))
        note.setObjectName("Muted")
        layout.addWidget(note)

    def create_placeholder(self, layout, name):

        card = QFrame()
        card.setObjectName("Card")

        box = QVBoxLayout(card)
        box.setContentsMargins(25, 25, 25, 25)

        icon = QLabel("◈")
        icon.setStyleSheet("font-size:35px;color:#a78bfa;")
        box.addWidget(icon)

        if name == "Settings":
            heading = QLabel(translate(self.language, "Application language"))
            heading.setStyleSheet("font-size:20px;font-weight:bold;color:white;")
            box.addWidget(heading)

            explanation = QLabel(
                translate(self.language, "Choose application language")
            )
            explanation.setObjectName("Muted")
            box.addWidget(explanation)

            self.language_selector = QComboBox()
            self.language_selector.addItem("English", "en")
            self.language_selector.addItem("Română", "ro")
            self.language_selector.setCurrentIndex(
                0 if self.language == "en" else 1
            )
            self.language_selector.setMaximumWidth(260)
            self.language_selector.currentIndexChanged.connect(
                self.change_language
            )
            box.addWidget(self.language_selector)

            self.language_note = QLabel(
                translate(self.language, "Language changes are applied immediately.")
            )
            self.language_note.setObjectName("Muted")
            box.addWidget(self.language_note)

        elif name == "About":
            heading = QLabel(translate(self.language, "About LeakHunterjAIL"))
            heading.setStyleSheet("font-size:20px;font-weight:bold;color:white;")
            box.addWidget(heading)

            description = QLabel(
                translate(
                    self.language,
                    "LeakHunterjAIL is a PlayStation resource hub for jailbreak research, homebrew applications, software and tutorials."
                )
            )
            description.setObjectName("Muted")
            description.setWordWrap(True)
            box.addWidget(description)

            creator = QLabel(
                f'{translate(self.language, "Created by")}: Lazar Constantin'
            )
            creator.setStyleSheet("font-size:14px;font-weight:bold;color:#c4a5ff;")
            box.addWidget(creator)

            version = QLabel(
                f'{translate(self.language, "Version")}: 0.2.0'
            )
            version.setObjectName("Muted")
            box.addWidget(version)

            credits = QLabel(translate(self.language, "Credits"))
            credits.setStyleSheet("font-size:15px;font-weight:bold;color:white;")
            box.addWidget(credits)

            trademarks = QLabel(
                translate(
                    self.language,
                    "All trademarks and project names belong to their respective owners."
                )
            )
            trademarks.setObjectName("Muted")
            trademarks.setWordWrap(True)
            box.addWidget(trademarks)

        else:
            heading = QLabel(translate(self.language, name))
            heading.setStyleSheet("font-size:20px;font-weight:bold;color:white;")
            box.addWidget(heading)

            description = QLabel(
                translate(
                    self.language,
                    "This section is ready for its content and database integration."
                )
            )
            description.setObjectName("Muted")
            description.setWordWrap(True)
            box.addWidget(description)

        box.addStretch()
        layout.addWidget(card, 1)

    def change_language(self, index):
        if not hasattr(self, "language_selector"):
            return

        language = self.language_selector.currentData()
        if language not in ("en", "ro") or language == self.language:
            return

        self.language = language
        save_language(language)
        self.apply_language()

    def apply_language(self):
        # Translate sidebar headings and navigation without changing layout.
        for label in self.sidebar_labels:
            key = label.property("translation_key")
            if key:
                label.setText(translate(self.language, key))

        for name, button in self.nav_buttons.items():
            button.setText("   " + translate(self.language, name))

        # Translate page titles and descriptions.
        for page in self.pages.values():
            for label in page.findChildren(QLabel):
                page_key = label.property("page_key")
                description_key = label.property("description_key")

                if page_key:
                    label.setText(translate(self.language, page_key))
                elif description_key:
                    label.setText(translate(self.language, description_key))

        # Translate interface text in the dashboard and placeholder pages.
        for label in self.findChildren(QLabel):
            original = label.property("lh_original_text")
            if original is None:
                original = label.text()
                label.setProperty("lh_original_text", original)
            label.setText(translate(self.language, original))

        for button in self.findChildren(QPushButton):
            if button.property("navigation_key"):
                continue
            original = button.property("lh_original_text")
            if original is None:
                original = button.text()
                button.setProperty("lh_original_text", original)
            button.setText(translate(self.language, original))

        self.search.setPlaceholderText(
            translate(self.language, "Search applications, tutorials, tools...")
        )

        for catalog in self.catalog_views.values():
            catalog.set_language(self.language)

        if hasattr(self, "video_center"):
            self.video_center.set_language(self.language)

    def filter_catalogs(self, value):

        for catalog in self.catalog_views.values():
            catalog.set_firmware_filter(value)

    def search_pages(self, text):

        for catalog in self.catalog_views.values():
            catalog.set_search_text(text)

        if not text.strip():
            return

        matches = [
            name for name in self.pages
            if text.lower() in name.lower()
        ]

        if len(matches) == 1:
            self.show_page(matches[0])

    def show_page(self, name):

        if name not in self.pages:
            return

        self.stack.setCurrentWidget(self.pages[name])

        for page, button in self.nav_buttons.items():
            button.setChecked(page == name)


if __name__ == "__main__":

    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setFont(QFont("DejaVu Sans", 10))
    app.setStyleSheet(STYLE)

    initialize_catalog()
    window = LeakHunter()
    window.show()

    sys.exit(app.exec())
