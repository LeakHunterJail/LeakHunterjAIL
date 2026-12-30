import json
import re
from pathlib import Path
from urllib.parse import urlparse, parse_qs

import requests

from PySide6.QtCore import Qt, QUrl, QSize
from PySide6.QtGui import QDesktopServices, QPixmap, QIcon
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QScrollArea
)

from core.i18n import translate


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "videos.json"

FIRST_VIDEO = "https://www.youtube.com/watch?v=G_WOnkDogFo"


class VideoCenterPage(QWidget):

    def __init__(self):
        super().__init__()

        self.language = "en"
        self.videos = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(10)

        self.description = QLabel(
            "Your YouTube video collection."
        )
        self.description.setObjectName("Muted")
        root.addWidget(self.description)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)

        self.container = QWidget()
        self.cards_layout = QVBoxLayout(self.container)
        self.cards_layout.setContentsMargins(2, 4, 8, 4)
        self.cards_layout.setSpacing(8)
        self.cards_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.scroll.setWidget(self.container)
        root.addWidget(self.scroll, 1)

        self.load_videos()

    def video_id_from_url(self, url):
        try:
            parsed = urlparse(url.strip())
            host = parsed.netloc.lower().split(":")[0]

            if host in ("youtu.be", "www.youtu.be"):
                video_id = parsed.path.strip("/").split("/")[0]

            elif host == "youtube.com" or host.endswith(".youtube.com"):
                if parsed.path == "/watch":
                    video_id = parse_qs(parsed.query).get("v", [""])[0]
                else:
                    parts = parsed.path.strip("/").split("/")
                    video_id = (
                        parts[1]
                        if len(parts) >= 2 and parts[0] in (
                            "shorts", "embed", "live"
                        )
                        else ""
                    )
            else:
                return None

            return (
                video_id
                if re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id)
                else None
            )

        except Exception:
            return None

    def fetch_metadata(self, url, video_id):
        response = requests.get(
            "https://www.youtube.com/oembed",
            params={"url": url, "format": "json"},
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()
        data = response.json()

        return {
            "title": data.get("title", ""),
            "channel": data.get("author_name", ""),
            "thumbnail": (
                f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg"
            )
        }

    def load_videos(self):
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

        if not DATA_FILE.exists():
            self.videos = [{"url": FIRST_VIDEO}]
            self.save_videos()
        else:
            try:
                self.videos = json.loads(
                    DATA_FILE.read_text(encoding="utf-8")
                )
                if not isinstance(self.videos, list):
                    self.videos = []
            except (OSError, ValueError):
                self.videos = []

        changed = False

        for video in self.videos:
            if not isinstance(video, dict):
                continue

            url = video.get("url", "")
            video_id = self.video_id_from_url(url)

            if video_id and not video.get("title"):
                try:
                    video.update(self.fetch_metadata(url, video_id))
                    video["video_id"] = video_id
                    changed = True
                except Exception as error:
                    print(f"[VIDEO INFO] {error}")

        if changed:
            self.save_videos()

        self.refresh()

    def save_videos(self):
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        DATA_FILE.write_text(
            json.dumps(self.videos, ensure_ascii=False, indent=4),
            encoding="utf-8"
        )

    def play_video(self, url):
        if self.video_id_from_url(url):
            QDesktopServices.openUrl(QUrl(url))

    def refresh(self):
        while self.cards_layout.count():
            item = self.cards_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        valid_videos = [
            video for video in self.videos
            if isinstance(video, dict)
            and self.video_id_from_url(video.get("url", ""))
        ]

        if not valid_videos:
            empty = QLabel(
                "No videos available."
                if self.language == "en"
                else "Nu există videoclipuri disponibile."
            )
            empty.setObjectName("Muted")
            empty.setStyleSheet("padding:20px;")
            self.cards_layout.addWidget(empty)
            return

        for video in valid_videos:
            self.add_video_card(video)

    def add_video_card(self, video):
        card = QFrame()
        card.setObjectName("Card")
        card.setMaximumHeight(108)

        row = QHBoxLayout(card)
        row.setContentsMargins(8, 8, 8, 8)
        row.setSpacing(12)

        video_id = self.video_id_from_url(video["url"])

        thumbnail = QPushButton()
        thumbnail.setFixedSize(160, 90)
        thumbnail.setCursor(Qt.CursorShape.PointingHandCursor)
        thumbnail.setToolTip("Play video")
        thumbnail.setStyleSheet("""
            QPushButton {
                background: #211b32;
                border: 0;
                border-radius: 6px;
                color: #a78bfa;
                font-size: 24px;
            }
            QPushButton:hover {
                background: #35264e;
                border: 1px solid #a78bfa;
            }
        """)

        thumbnail.setText("▶")

        thumbnail_url = video.get(
            "thumbnail",
            f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg"
        )

        try:
            response = requests.get(thumbnail_url, timeout=8)
            response.raise_for_status()

            pixmap = QPixmap()
            if pixmap.loadFromData(response.content):
                thumbnail.setIcon(QIcon(pixmap))
                thumbnail.setIconSize(QSize(160, 90))
                thumbnail.setText("")
        except Exception as error:
            print(f"[VIDEO THUMBNAIL] {error}")

        thumbnail.clicked.connect(
            lambda checked=False, link=video["url"]:
                self.play_video(link)
        )

        row.addWidget(thumbnail)

        details = QVBoxLayout()
        details.setSpacing(4)

        title = QPushButton(
            video.get("title") or f"YouTube video ({video_id})"
        )
        title.setCursor(Qt.CursorShape.PointingHandCursor)
        title.setToolTip("Play video")
        title.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                color: #eeeaf5;
                text-align: left;
                font-size: 13px;
                font-weight: bold;
                padding: 2px;
            }
            QPushButton:hover {
                color: #a78bfa;
            }
        """)
        title.setMaximumHeight(38)
        title.setMinimumHeight(24)

        title.clicked.connect(
            lambda checked=False, link=video["url"]:
                self.play_video(link)
        )

        channel = QLabel(video.get("channel", "YouTube"))
        channel.setObjectName("Muted")

        details.addWidget(title)
        details.addWidget(channel)
        details.addStretch()

        row.addLayout(details, 1)

        self.cards_layout.addWidget(card)

    def set_language(self, language):
        self.language = language

        self.description.setText(
            "Your YouTube video collection."
            if language == "en"
            else "Colecția ta de videoclipuri YouTube."
        )
        self.refresh()
