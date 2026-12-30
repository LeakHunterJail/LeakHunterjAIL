from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QScrollArea, QComboBox,
    QApplication
)

from core.catalog import get_resources
from core.i18n import translate


class CatalogPage(QWidget):

    def __init__(self, section):
        super().__init__()

        self.section = section
        self.language = "en"
        self.resources = get_resources(section)
        self.search_text = ""
        self.firmware_filter = "All versions"

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(12)

        self.count_label = QLabel()
        self.count_label.setStyleSheet(
            "color:#a78bfa;font-size:11px;font-weight:bold;"
        )
        root.addWidget(self.count_label)

        filter_row = QHBoxLayout()

        self.kind_filter = QComboBox()
        self.kind_filter.addItem("All categories", "All categories")

        categories = sorted({
            item["kind"] for item in self.resources
        })

        self.kind_filter.addItems(categories)
        self.kind_filter.currentTextChanged.connect(
            lambda _: self.refresh()
        )

        filter_row.addWidget(self.kind_filter)
        filter_row.addStretch()

        root.addLayout(filter_row)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)

        self.container = QWidget()
        self.cards_layout = QVBoxLayout(self.container)
        self.cards_layout.setContentsMargins(2, 5, 8, 5)
        self.cards_layout.setSpacing(12)
        self.cards_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.scroll.setWidget(self.container)
        root.addWidget(self.scroll, 1)

        self.refresh()

    def set_language(self, language):
        self.language = language
        self.kind_filter.setItemText(
            0, translate(language, "All categories")
        )
        self.refresh()

    def set_search_text(self, text):
        self.search_text = text.strip().lower()
        self.refresh()

    def set_firmware_filter(self, value):
        self.firmware_filter = value
        self.refresh()

    def matches_filter(self, item):

        query = self.search_text

        searchable = " ".join(str(item.get(k, "")) for k in (
            "title", "description", "platform", "kind",
            "compatibility", "source", "notes"
        )).lower()

        if query and query not in searchable:
            return False

        selected_kind = self.kind_filter.currentData() or self.kind_filter.currentText()

        if selected_kind != "All categories":
            if item["kind"] != selected_kind:
                return False

        selected = self.firmware_filter.split("•")[0].strip()

        platform_sections = (
            "PS4 Jailbreak",
            "PS5 Jailbreak",
            "Homebrew Store",
            "Downloads",
            "Firmware Database"
        )

        if self.section == "PS4 Jailbreak":
            selected = "PS4"
        elif self.section == "PS5 Jailbreak":
            selected = "PS5"

        if self.section in platform_sections and selected in ("PS4", "PS5"):

            platform = item.get("platform", "")

            if selected not in platform and platform not in ("PC",):
                return False

        return True

    def clear_cards(self):

        while self.cards_layout.count():

            child = self.cards_layout.takeAt(0)
            widget = child.widget()

            if widget:
                widget.deleteLater()

    def refresh(self):

        self.clear_cards()

        visible = [
            item for item in self.resources
            if self.matches_filter(item)
        ]

        self.count_label.setText(
            f"{len(visible)} {translate(self.language, "RESOURCES AVAILABLE")}"
        )

        for item in visible:
            self.add_card(item)

        if not visible:
            empty = QLabel(translate(self.language, "No resources match your search."))
            empty.setStyleSheet(
                "color:#9993aa;padding:25px;font-size:13px;"
            )
            self.cards_layout.addWidget(empty)

    def add_card(self, item):

        card = QFrame()
        card.setObjectName("Card")
        card.setStyleSheet("""
            QFrame#Card {
                background:#15131e;
                border:1px solid #292438;
                border-radius:12px;
            }
            QFrame#Card:hover {
                border:1px solid #8251c9;
            }
        """)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 15, 18, 15)
        layout.setSpacing(8)

        header = QHBoxLayout()

        title = QLabel(item["title"])
        title.setStyleSheet(
            "font-size:16px;font-weight:bold;color:white;"
        )
        title.setWordWrap(True)

        status = QLabel(item["status"])
        status.setStyleSheet("""
            color:#c4a5ff;
            background:#302047;
            border-radius:6px;
            padding:5px 8px;
            font-size:9px;
        """)

        header.addWidget(title, 1)
        header.addWidget(status)

        layout.addLayout(header)

        description = QLabel(item["description"])
        description.setStyleSheet(
            "color:#aaa5b8;font-size:12px;"
        )
        description.setWordWrap(True)
        layout.addWidget(description)

        metadata = QLabel(
            f'{item["platform"]}  •  {item["kind"]}'
        )
        metadata.setStyleSheet(
            "color:#a78bfa;font-size:10px;font-weight:bold;"
        )
        layout.addWidget(metadata)

        compatibility = QLabel(
            translate(self.language, "Compatibility: ") + item["compatibility"]
        )
        compatibility.setStyleSheet(
            "color:#d2cce0;font-size:11px;"
        )
        compatibility.setWordWrap(True)
        layout.addWidget(compatibility)

        source = QLabel(translate(self.language, "Source: ") + item["source"])
        source.setStyleSheet(
            "color:#9993aa;font-size:10px;"
        )
        layout.addWidget(source)

        notes = QLabel(item["notes"])
        notes.setStyleSheet(
            "color:#8f899e;font-size:10px;"
        )
        notes.setWordWrap(True)
        layout.addWidget(notes)

        actions = QHBoxLayout()

        open_button = QPushButton(translate(self.language, "Open official source  ↗"))
        open_button.setObjectName("Action")
        open_button.setCursor(Qt.CursorShape.PointingHandCursor)
        open_button.clicked.connect(
            lambda checked=False, url=item["url"]:
                QDesktopServices.openUrl(QUrl(url))
        )

        copy_button = QPushButton(translate(self.language, "Copy link"))
        copy_button.setCursor(Qt.CursorShape.PointingHandCursor)
        copy_button.setStyleSheet("""
            QPushButton {
                background:#211b32;
                color:#c4a5ff;
                border:1px solid #38264e;
                border-radius:8px;
                padding:9px 13px;
            }
            QPushButton:hover {
                background:#302047;
            }
        """)
        copy_button.clicked.connect(
            lambda checked=False, url=item["url"]:
                QApplication.clipboard().setText(url)
        )

        actions.addWidget(open_button)
        actions.addWidget(copy_button)
        actions.addStretch()

        layout.addLayout(actions)

        self.cards_layout.addWidget(card)
