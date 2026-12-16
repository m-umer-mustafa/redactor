import os

from PyQt6.QtCore import QEasingCurve, QPoint, QPropertyAnimation, Qt, QTimer, pyqtSignal, QRect, QRectF
from PyQt6.QtGui import QPainter, QColor, QPainterPath, QPen
from PyQt6.QtWidgets import (
    QFrame,
    QGraphicsOpacityEffect,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

import theme

SUPPORTED = (".pdf", ".docx")


def set_kind(button: QPushButton, kind: str) -> QPushButton:
    """Tag a button for the stylesheet (secondary, danger, icon)."""
    button.setProperty("kind", kind)
    button.style().unpolish(button)
    button.style().polish(button)
    return button


def restyle(widget: QWidget) -> None:
    widget.style().unpolish(widget)
    widget.style().polish(widget)


class MultiFileDropZone(QFrame):
    filesDropped = pyqtSignal(list)
    browseRequested = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setAcceptDrops(True)
        self.setObjectName("dropzone")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(6)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel("Drop PDFs or Word files here")
        title.setObjectName("DropTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("Add as many as you like. They're read here and never uploaded.")
        subtitle.setObjectName("Muted")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.browse_btn = set_kind(QPushButton("Choose files…"), "secondary")
        self.browse_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.browse_btn.clicked.connect(self.browseRequested.emit)

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(10)
        layout.addWidget(self.browse_btn, alignment=Qt.AlignmentFlag.AlignCenter)

    def _set_hot(self, hot: bool):
        self.setProperty("hot", "true" if hot else "false")
        restyle(self)

    @staticmethod
    def _accepted(event) -> list:
        files = [u.toLocalFile() for u in event.mimeData().urls()]
        return [f for f in files if os.path.isfile(f) and f.lower().endswith(SUPPORTED)]

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls() and self._accepted(event):
            self._set_hot(True)
            event.acceptProposedAction()
            return
        event.ignore()

    def dragLeaveEvent(self, _event):
        self._set_hot(False)

    def dropEvent(self, event):
        self._set_hot(False)
        accepted = self._accepted(event)
        if accepted:
            self.filesDropped.emit(accepted)
            event.acceptProposedAction()
            return
        event.ignore()


class RowActionWidget(QWidget):
    cancelRequested = pyqtSignal(str)
    reviewRequested = pyqtSignal(str)

    def __init__(self, file_id: str):
        super().__init__()
        self.file_id = file_id

        layout = QHBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)
        layout.setSpacing(6)

        self.review_btn = QPushButton("Review")
        self.review_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.review_btn.setMinimumWidth(92)
        self.review_btn.setVisible(False)
        self.review_btn.clicked.connect(lambda: self.reviewRequested.emit(self.file_id))

        self.cancel_btn = set_kind(QPushButton("Remove"), "icon")
        self.cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.cancel_btn.setMinimumWidth(80)
        self.cancel_btn.setToolTip("Stop and remove this file from the batch")
        self.cancel_btn.clicked.connect(lambda: self.cancelRequested.emit(self.file_id))

        layout.addWidget(self.review_btn)
        layout.addWidget(self.cancel_btn)

    def set_review_visible(self, visible: bool):
        self.review_btn.setVisible(visible)

    def set_cancel_enabled(self, enabled: bool):
        self.cancel_btn.setEnabled(enabled)


class ToastNotification(QWidget):
    """
    A paper slip that rises into the bottom-right corner of the window, then fades.

    It is a child widget (not a separate window), so it always sits inside the app.
    One timer is restarted for every message, so a quick run of toasts doesn't cut
    the latest one short, and the hide step is only attached while fading out.
    """

    def __init__(self, parent: QWidget):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)

        shell = QFrame(self)
        shell.setObjectName("toastShell")
        self.label = QLabel("")
        shell_layout = QVBoxLayout(shell)
        shell_layout.setContentsMargins(0, 0, 0, 0)
        shell_layout.addWidget(self.label)

        wrapper = QVBoxLayout(self)
        wrapper.setContentsMargins(0, 0, 0, 0)
        wrapper.addWidget(shell)

        self.opacity = QGraphicsOpacityEffect(self)
        self.setGraphicsEffect(self.opacity)
        self.opacity.setOpacity(0.0)

        self.slide_anim = QPropertyAnimation(self, b"pos", self)
        self.slide_anim.setDuration(240)
        self.slide_anim.setEasingCurve(QEasingCurve.Type.OutQuint)

        self.fade_anim = QPropertyAnimation(self.opacity, b"opacity", self)
        self.fade_anim.setDuration(200)
        self.fade_anim.setEasingCurve(QEasingCurve.Type.OutCubic)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self._fade_out)

        self.hide()

    def _detach_hide(self):
        try:
            self.fade_anim.finished.disconnect(self.hide)
        except TypeError:
            pass

    def show_toast(self, message: str, duration_ms: int = 3000):
        parent = self.parentWidget()
        if parent is None:
            return
        self._detach_hide()
        self.label.setText(message)
        # polish first so the stylesheet's padding counts toward the size
        # the shell and wrapper have no margins, so the toast is exactly the label's size;
        # the layout's cached hint goes stale between messages
        self.label.ensurePolished()
        self.resize(self.label.sizeHint())

        end = QPoint(parent.width() - self.width() - 24, parent.height() - self.height() - 24)
        start = QPoint(end.x(), end.y() + 14)
        already_up = self.isVisible() and self.opacity.opacity() > 0.5

        self.show()
        self.raise_()
        self.slide_anim.stop()
        if already_up:
            self.move(end)
        else:
            self.slide_anim.setStartValue(start)
            self.slide_anim.setEndValue(end)
            self.slide_anim.start()

        self.fade_anim.stop()
        self.fade_anim.setStartValue(self.opacity.opacity())
        self.fade_anim.setEndValue(1.0)
        self.fade_anim.start()

        self.timer.start(duration_ms)

    def _fade_out(self):
        self.fade_anim.stop()
        self.fade_anim.setStartValue(self.opacity.opacity())
        self.fade_anim.setEndValue(0.0)
        self._detach_hide()
        self.fade_anim.finished.connect(self.hide)
        self.fade_anim.start()


class BackgroundProgressBanner(QFrame):
    """Shown on other pages while files are still being read in the background."""

    def __init__(self):
        super().__init__()
        self.setObjectName("progressBanner")
        row = QHBoxLayout(self)
        row.setContentsMargins(14, 8, 14, 8)
        self.label = QLabel("No active jobs")
        row.addWidget(self.label)
        self.hide()

    def update_text(self, text: str):
        self.label.setText(text)


class WalkthroughOverlay(QWidget):
    completed = pyqtSignal()

    def __init__(self, parent: QWidget):
        super().__init__(parent)
        self.target_widget = None
        self.message = ""
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, False)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.tooltip = QFrame(self)
        self.tooltip.setStyleSheet(
            f"""
            QFrame {{ background-color: {theme.PAPER}; border-radius: 12px; }}
            QLabel {{ color: {theme.PAPER_INK}; font-size: 11pt; padding: 12px; background: transparent; }}
            QPushButton {{ background-color: {theme.BAR}; color: {theme.PAPER}; border: none;
                           padding: 8px 16px; border-radius: 7px; font-weight: 650; }}
            QPushButton:hover {{ background-color: #2a2a2a; }}
            """
        )
        vbox = QVBoxLayout(self.tooltip)

        self.lbl_msg = QLabel()
        self.lbl_msg.setWordWrap(True)
        self.lbl_msg.setMinimumWidth(260)
        vbox.addWidget(self.lbl_msg)

        btn_layout = QHBoxLayout()
        self.btn_next = QPushButton("Next")
        self.btn_next.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_next.clicked.connect(self.on_next)
        btn_layout.addStretch()
        btn_layout.addWidget(self.btn_next)
        vbox.addLayout(btn_layout)

        self.tooltip.hide()
        self.hide()

    def set_target(self, widget: QWidget, message: str, btn_text: str = "Next"):
        self.target_widget = widget
        self.lbl_msg.setText(message)
        self.btn_next.setText(btn_text)

        if self.parentWidget():
            self.resize(self.parentWidget().size())

        self.tooltip.adjustSize()
        tt_w = self.tooltip.width()
        tt_h = self.tooltip.height()
        if self.target_widget:
            local_pos = self.mapFromGlobal(self.target_widget.mapToGlobal(QPoint(0, 0)))
            x = local_pos.x() + (self.target_widget.width() - tt_w) // 2
            y = local_pos.y() + self.target_widget.height() + 15
            x = max(10, min(x, self.width() - tt_w - 10))
            if y + tt_h > self.height() - 10:
                y = local_pos.y() - tt_h - 10
            self.tooltip.move(x, y)
        else:
            self.tooltip.move((self.width() - tt_w) // 2, (self.height() - tt_h) // 2)
        self.tooltip.show()

        self.show()
        self.raise_()
        self.update()

    def on_next(self):
        self.completed.emit()

    def _target_rect(self, pad: int) -> QRect | None:
        if not (self.target_widget and self.target_widget.isVisible()):
            return None
        local_pos = self.mapFromGlobal(self.target_widget.mapToGlobal(QPoint(0, 0)))
        rect = QRect(local_pos, self.target_widget.size())
        rect.adjust(-pad, -pad, pad, pad)
        return rect

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        path = QPainterPath()
        path.addRect(QRectF(self.rect()))
        rect = self._target_rect(4)
        if rect is not None:
            hole = QPainterPath()
            hole.addRoundedRect(QRectF(rect), 10, 10)
            path = path.subtracted(hole)
            painter.fillPath(path, QColor(0, 0, 0, 190))
            pen = QPen(QColor(theme.PAPER))
            pen.setWidth(2)
            painter.setPen(pen)
            painter.drawRoundedRect(QRectF(rect), 10, 10)
        else:
            painter.fillPath(path, QColor(0, 0, 0, 190))

    def mousePressEvent(self, event):
        rect = self._target_rect(6)
        if rect is not None and rect.contains(event.pos()):
            # let the click reach the real button under the cut-out
            self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
            event.ignore()
            return
        event.accept()

    def mouseReleaseEvent(self, event):
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, False)
        event.ignore()
