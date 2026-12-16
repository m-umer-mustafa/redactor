"""
The Redactor's look: a redaction desk.

Dark graphite desk, a sheet of paper for the document under review, and black bars
for what gets removed. Primary actions are paper-coloured (the thing you hand back);
the red is a rubber stamp and is used only for the mark and for destructive steps.
Every colour lives here so the pages don't carry their own.
"""

import os
import sys


def _asset(name: str) -> str:
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, "assets", name).replace("\\", "/")


CHECK = _asset("check.svg")
UP = _asset("up.svg")
DOWN = _asset("down.svg")

DESK = "#151515"
DESK_2 = "#1c1c1c"
PANEL = "#202020"
SIDEBAR = "#0e0e0e"
LINE = "#2e2e2e"
LINE_2 = "#3a3a3a"
TEXT = "#ece9e2"
MUTED = "#a29e95"
PAPER = "#f2eee5"
PAPER_LINE = "#d9d3c6"
PAPER_INK = "#1d1b18"
BAR = "#0b0b0b"
BAR_TEXT = "#f2eee5"
KEEP = "#3f7d58"
STAMP = "#d2412b"
STAMP_DIM = "#5a1f16"

UI_FONT = "Segoe UI Variable Text"
DISPLAY_FONT = "Segoe UI Variable Display"
DOC_FONT = "Georgia"

QSS = f"""
* {{
    font-family: '{UI_FONT}', 'Segoe UI', sans-serif;
    font-size: 10pt;
    color: {TEXT};
}}
QMainWindow, QStackedWidget, QStackedWidget > QWidget, QScrollArea, QScrollArea > QWidget > QWidget {{
    background-color: {DESK};
}}
QToolTip {{
    background-color: {PANEL};
    color: {TEXT};
    border: 1px solid {LINE_2};
    padding: 6px 8px;
}}

/* ---------- sidebar ---------- */
#Sidebar {{
    background-color: {SIDEBAR};
    border: none;
    border-right: 1px solid {LINE};
}}
#Wordmark {{
    font-family: '{DISPLAY_FONT}', 'Segoe UI', sans-serif;
    font-size: 15pt;
    font-weight: 700;
}}
#SidebarNote {{
    color: {MUTED};
    font-size: 9pt;
}}
QPushButton#NavButton {{
    text-align: left;
    padding: 10px 14px;
    border-radius: 8px;
    border: none;
    color: {MUTED};
    background-color: transparent;
    font-size: 10.5pt;
    font-weight: 500;
}}
QPushButton#NavButton:hover:!checked {{
    color: {TEXT};
    background-color: #1a1a1a;
}}
QPushButton#NavButton:checked {{
    color: {TEXT};
    background-color: {PANEL};
    font-weight: 650;
}}

/* ---------- type ---------- */
QLabel {{
    background: transparent;
}}
#PageTitle {{
    font-family: '{DISPLAY_FONT}', 'Segoe UI', sans-serif;
    font-size: 22pt;
    font-weight: 700;
}}
#PageLede, #Muted {{
    color: {MUTED};
    font-size: 10.5pt;
}}
#SectionTitle {{
    font-family: '{DISPLAY_FONT}', 'Segoe UI', sans-serif;
    font-size: 12.5pt;
    font-weight: 650;
    padding-top: 10px;
}}
#StatValue {{
    font-family: '{DISPLAY_FONT}', 'Segoe UI', sans-serif;
    font-size: 26pt;
    font-weight: 700;
}}
#StatLabel {{
    color: {MUTED};
}}
#StatCard {{
    background-color: {DESK_2};
    border: 1px solid {LINE};
    border-radius: 12px;
}}

/* ---------- buttons ---------- */
QPushButton {{
    background-color: {PAPER};
    color: {PAPER_INK};
    border: 1px solid {PAPER};
    border-radius: 8px;
    padding: 9px 18px;
    font-weight: 650;
    min-height: 20px;
}}
QPushButton:hover {{
    background-color: #ffffff;
    border-color: #ffffff;
}}
QPushButton:pressed {{
    background-color: {PAPER_LINE};
}}
QPushButton:disabled {{
    background-color: {PANEL};
    border-color: {LINE};
    color: #6b6862;
}}
QPushButton:focus {{
    outline: none;
}}
QPushButton[kind="secondary"] {{
    background-color: transparent;
    color: {TEXT};
    border: 1px solid {LINE_2};
}}
QPushButton[kind="secondary"]:hover {{
    border-color: {MUTED};
    background-color: #1a1a1a;
}}
QPushButton[kind="danger"] {{
    background-color: transparent;
    color: #f08a77;
    border: 1px solid {STAMP_DIM};
}}
QPushButton[kind="danger"]:hover {{
    background-color: {STAMP_DIM};
    color: #ffffff;
}}
QPushButton[armed="true"] {{
    background-color: {STAMP};
    border-color: {STAMP};
    color: #ffffff;
}}
QPushButton[kind="icon"] {{
    background-color: transparent;
    border: 1px solid transparent;
    color: {MUTED};
    padding: 4px 8px;
    font-weight: 600;
}}
QPushButton[kind="icon"]:hover {{
    color: #f08a77;
    border-color: {STAMP_DIM};
}}

/* ---------- inputs ---------- */
QLineEdit, QComboBox, QSpinBox, QTextEdit#Field {{
    background-color: {DESK_2};
    border: 1px solid {LINE_2};
    border-radius: 8px;
    padding: 7px 10px;
    selection-background-color: {PAPER};
    selection-color: {PAPER_INK};
}}
QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QTextEdit#Field:focus {{
    border-color: {PAPER};
}}
QSpinBox {{
    padding-right: 28px;
}}
QSpinBox::up-button, QSpinBox::down-button {{
    subcontrol-origin: border;
    width: 24px;
    border: none;
    border-left: 1px solid {LINE_2};
    background: {PANEL};
}}
QSpinBox::up-button {{ subcontrol-position: top right; border-top-right-radius: 8px; }}
QSpinBox::down-button {{ subcontrol-position: bottom right; border-bottom-right-radius: 8px; }}
QSpinBox::up-button:hover, QSpinBox::down-button:hover {{ background: {LINE_2}; }}
QSpinBox::up-arrow {{ image: url("{UP}"); width: 10px; height: 10px; }}
QSpinBox::down-arrow {{ image: url("{DOWN}"); width: 10px; height: 10px; }}
QComboBox::drop-down {{
    border: none;
    width: 24px;
}}
QComboBox::down-arrow {{
    image: url("{DOWN}");
    width: 10px;
    height: 10px;
}}
QComboBox QAbstractItemView {{
    background-color: {PANEL};
    border: 1px solid {LINE_2};
    selection-background-color: {LINE_2};
}}
QCheckBox {{
    spacing: 8px;
    padding: 3px 0;
}}
QCheckBox::indicator {{
    width: 16px;
    height: 16px;
    border-radius: 4px;
    border: 1px solid {LINE_2};
    background-color: {DESK_2};
}}
QCheckBox::indicator:checked {{
    background-color: {PAPER};
    border-color: {PAPER};
    image: url("{CHECK}");
}}
QCheckBox:disabled {{
    color: #6b6862;
}}
QSlider::groove:horizontal {{
    height: 4px;
    background: {LINE_2};
    border-radius: 2px;
}}
QSlider::sub-page:horizontal {{
    background: {PAPER};
    border-radius: 2px;
}}
QSlider::handle:horizontal {{
    background: {PAPER};
    width: 16px;
    height: 16px;
    margin: -6px 0;
    border-radius: 8px;
}}

/* ---------- tables and lists ---------- */
QTableWidget, QListWidget {{
    background-color: {DESK_2};
    alternate-background-color: #1f1f1f;
    border: 1px solid {LINE};
    border-radius: 10px;
    gridline-color: transparent;
    outline: none;
}}
QTableWidget::item {{
    padding: 4px 10px;
    border-bottom: 1px solid {LINE};
}}
QHeaderView::section {{
    background-color: {DESK_2};
    color: {MUTED};
    border: none;
    border-bottom: 1px solid {LINE_2};
    padding: 8px 10px;
    font-weight: 600;
}}
QListWidget::item {{
    padding: 7px 8px;
    border-radius: 6px;
}}
QListWidget::item:hover {{
    background-color: #262626;
}}
QListWidget::item:selected {{
    background-color: {LINE_2};
    color: {TEXT};
}}
QListWidget::indicator {{
    width: 15px;
    height: 15px;
    border-radius: 3px;
    border: 1px solid {LINE_2};
    background-color: {DESK};
}}
QListWidget::indicator:checked {{
    background-color: {PAPER};
    border: 1px solid {PAPER};
    image: url("{CHECK}");
}}
QProgressBar {{
    background-color: {LINE};
    border: none;
    border-radius: 3px;
    height: 6px;
    max-height: 6px;
    text-align: center;
    color: transparent;
}}
QProgressBar::chunk {{
    background-color: {PAPER};
    border-radius: 3px;
}}

/* ---------- the document under review ---------- */
QTextEdit#Paper {{
    background-color: {PAPER};
    color: {PAPER_INK};
    border: 1px solid {PAPER_LINE};
    border-radius: 4px;
    padding: 28px 34px;
    font-family: '{DOC_FONT}', serif;
    font-size: 11pt;
    selection-background-color: #f1c84b;
    selection-color: {PAPER_INK};
}}
QTextEdit#Paper QScrollBar::handle:vertical {{
    background: #cdc5b4;
}}
QListWidget#Recent {{
    background: transparent;
    border: none;
    border-top: 1px solid {LINE};
}}
QListWidget#Recent::item {{
    border-radius: 0;
    border-bottom: 1px solid {LINE};
    padding: 0 4px;
}}
QListWidget#Recent::item:hover {{
    background: transparent;
}}
#LegendBar {{
    background-color: {BAR};
    color: {BAR_TEXT};
    border-radius: 3px;
    padding: 3px 10px;
    font-weight: 600;
}}
#LegendKeep {{
    color: {TEXT};
    border-bottom: 2px dashed {KEEP};
    padding: 3px 2px;
    font-weight: 600;
}}
#Context {{
    color: {MUTED};
    font-size: 10.5pt;
}}

/* ---------- drop zone, banner, toast, menus ---------- */
#dropzone {{
    border: 2px dashed {LINE_2};
    border-radius: 14px;
    background-color: {DESK_2};
}}
#dropzone[hot="true"] {{
    border-color: {PAPER};
    background-color: #232323;
}}
#DropTitle {{
    font-family: '{DISPLAY_FONT}', 'Segoe UI', sans-serif;
    font-size: 16pt;
    font-weight: 700;
}}
#progressBanner {{
    background-color: {PANEL};
    border: 1px solid {LINE_2};
    border-radius: 10px;
}}
#toastShell {{
    background-color: {PAPER};
    border-radius: 10px;
}}
#toastShell QLabel {{
    color: {PAPER_INK};
    font-weight: 600;
    padding: 10px 16px;
}}
QMenu {{
    background-color: {PANEL};
    border: 1px solid {LINE_2};
    padding: 4px;
}}
QMenu::item {{
    padding: 7px 18px;
    border-radius: 5px;
}}
QMenu::item:selected {{
    background-color: {LINE_2};
}}
QScrollBar:vertical {{
    background: transparent;
    width: 10px;
    margin: 2px;
}}
QScrollBar::handle:vertical {{
    background: {LINE_2};
    border-radius: 4px;
    min-height: 30px;
}}
QScrollBar::add-line, QScrollBar::sub-line {{
    height: 0;
}}
QDialog {{
    background-color: {DESK};
}}
"""


ENTITY_SINGULAR = {
    "PERSON": "Name",
    "LOCATION": "Place",
    "ORGANIZATION": "Organisation",
    "EMAIL_ADDRESS": "Email",
    "EMAIL": "Email",
    "PHONE_NUMBER": "Phone",
    "PHONE": "Phone",
    "PHONE_NUMBER_FALLBACK": "Phone",
    "US_SSN": "SSN",
    "CREDIT_CARD": "Card number",
    "CREDIT_CARD_SPACED": "Card number",
    "CURRENCY_AMOUNT": "Amount",
    "MONEY": "Amount",
    "DATE": "Date",
    "DATE_DOB": "Date of birth",
    "TIME": "Time",
    "IBAN": "IBAN",
    "IBAN_CODE": "IBAN",
    "GLOBAL_IBAN": "IBAN",
    "SWIFT_CODE": "SWIFT code",
    "ROUTING_OR_ACCOUNT_NUMBER": "Account number",
    "ALPHANUMERIC_ID": "ID number",
    "ROBUST_ADDRESS_BLOCK": "Address",
    "INTERNATIONAL_ADDRESS": "Address",
    "MEDICAL_INSTITUTION": "Hospital",
    "MANUAL_REDACTION": "Added by you",
}


def entity_label(entity_type: str) -> str:
    return ENTITY_SINGULAR.get(entity_type, entity_type.replace("_", " ").capitalize())


def wordmark_html() -> str:
    """'The' sits under a bar: the product's one job, shown in its own name."""
    return (
        f"<span style='background-color:{TEXT}; color:{TEXT};'>&nbsp;The&nbsp;</span>"
        f"&nbsp;Redactor"
    )
