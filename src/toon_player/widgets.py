"""Custom-painted widgets: how each piece looks.

They know nothing about songs or playback; window.py tells them what to show.
"""

from pathlib import Path

from PySide6.QtCore import (
    QModelIndex,
    QPersistentModelIndex,
    QRectF,
    QSize,
    Qt,
    Signal,
)
from PySide6.QtGui import (
    QColor,
    QMouseEvent,
    QPainter,
    QPainterPath,
    QPaintEvent,
    QPen,
)
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import (
    QLabel,
    QPushButton,
    QSlider,
    QStyle,
    QStyledItemDelegate,
    QStyleOptionSlider,
    QStyleOptionViewItem,
    QWidget,
)

ASSETS = Path(__file__).with_name("assets")

INK = QColor("#2a1d14")
WOOD = QColor("#5e412c")
ACCENT = QColor("#b5834a")
CREAM = QColor("#ead9b5")
LIGHT_CREAM = QColor("#f6ecd2")

# Marks a row of the song list whose file cannot be played
DAMAGED_ROLE = Qt.ItemDataRole.UserRole + 1


def load_svg(name: str) -> QSvgRenderer:
    """Load an image from the assets folder, e.g. 'icons/play.svg'."""
    return QSvgRenderer(str(ASSETS / name))


class SvgPicture(QWidget):
    """Shows an SVG at its own size, optionally as a framed rounded picture."""

    def __init__(self, name: str, parent: QWidget, radius: int = 0) -> None:
        super().__init__(parent)
        self.renderer = load_svg(name)
        self.radius = radius
        self.setFixedSize(self.renderer.defaultSize())

    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        area = QRectF(self.rect())
        if not self.radius:
            self.renderer.render(painter, area)
            return
        frame = area.adjusted(1.5, 1.5, -1.5, -1.5)
        path = QPainterPath()
        path.addRoundedRect(frame, self.radius, self.radius)
        painter.setClipPath(path)
        self.renderer.render(painter, area)
        painter.setClipping(False)
        painter.setPen(QPen(INK, 3))
        painter.drawPath(path)


class ToonButton(QPushButton):
    """A chunky button with an ink base; its face sinks when pressed."""

    MARGIN = 2

    def __init__(
        self,
        icon: str,
        tooltip: str,
        parent: QWidget,
        color: QColor = CREAM,
        radius: int = 8,
        depth: int = 3,
    ) -> None:
        super().__init__(parent)
        self.color = color
        self.radius = radius
        self.depth = depth
        self.set_icon(icon, tooltip)
        face = self.renderer.defaultSize()
        self.setFixedSize(
            face.width() + 2 * self.MARGIN, face.height() + 2 * self.MARGIN + depth
        )
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        # Keyboard users reach it with Tab; a mouse click does not leave a focus ring
        self.setFocusPolicy(Qt.FocusPolicy.TabFocus)

    def set_icon(self, icon: str, tooltip: str) -> None:
        self.renderer = load_svg(f"icons/{icon}.svg")
        self.setToolTip(tooltip)
        self.setAccessibleName(tooltip)
        self.update()

    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        margin = self.MARGIN
        face = QRectF(self.rect()).adjusted(
            margin, margin, -margin, -margin - self.depth
        )
        painter.setPen(QPen(INK, 3))
        painter.setBrush(INK)
        painter.drawRoundedRect(
            face.translated(0, self.depth), self.radius, self.radius
        )

        if self.isDown() or self.isChecked():
            face.translate(0, self.depth - 1)
        color = self.color
        if self.isEnabled() and self.underMouse():
            color = color.lighter(112)
        painter.setPen(QPen(LIGHT_CREAM if self.hasFocus() else INK, 2.6))
        painter.setBrush(color)
        painter.drawRoundedRect(face, self.radius, self.radius)

        if not self.isEnabled():
            painter.setOpacity(0.35)
        self.renderer.render(painter, face)


class ClickableSlider(QSlider):
    """A horizontal slider that reports clicks on the bar, outside its handle."""

    # x and width, in pixels, of the stretch the center of the handle can travel
    bar_clicked = Signal(int, int)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        option = QStyleOptionSlider()
        self.initStyleOption(option)
        handle = self.style().subControlRect(
            QStyle.ComplexControl.CC_Slider,
            option,
            QStyle.SubControl.SC_SliderHandle,
            self,
        )
        point = event.position().toPoint()
        if event.button() != Qt.MouseButton.LeftButton or handle.contains(point):
            super().mousePressEvent(event)
            return
        self.bar_clicked.emit(
            point.x() - handle.width() // 2, self.width() - handle.width()
        )


class ElidedLabel(QLabel):
    """A one-line label that ends long texts with '…' instead of growing."""

    def setText(self, text: str) -> None:
        super().setText(text)
        self.setToolTip(text)

    def visible_text(self) -> str:
        return self.fontMetrics().elidedText(
            self.text(), Qt.TextElideMode.ElideRight, self.contentsRect().width()
        )

    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.drawText(
            self.contentsRect(), Qt.AlignmentFlag.AlignVCenter, self.visible_text()
        )


class SongDelegate(QStyledItemDelegate):
    """Paints each row of the list: number, name and the 'now playing' plate."""

    ROW_HEIGHT = 32

    def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)
        self.current_row = -1

    def sizeHint(
        self, option: QStyleOptionViewItem, index: QModelIndex | QPersistentModelIndex
    ) -> QSize:
        return QSize(0, self.ROW_HEIGHT)

    def paint(
        self,
        painter: QPainter,
        option: QStyleOptionViewItem,
        index: QModelIndex | QPersistentModelIndex,
    ) -> None:
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        is_current = index.row() == self.current_row
        plate = QRectF(option.rect).adjusted(2, 1.5, -2, -3.5)
        if is_current:
            painter.setPen(QPen(INK, 2.5))
            painter.setBrush(INK)
            painter.drawRoundedRect(plate.translated(0, 2), 8, 8)
            painter.setBrush(ACCENT)
            painter.drawRoundedRect(plate, 8, 8)
        elif option.state & QStyle.StateFlag.State_Selected:
            painter.setPen(QPen(WOOD, 1.5, Qt.PenStyle.DashLine))
            painter.drawRoundedRect(plate, 8, 8)
        elif option.state & QStyle.StateFlag.State_MouseOver:
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(LIGHT_CREAM)
            painter.drawRoundedRect(plate, 8, 8)

        font = option.font
        font.setPixelSize(13)
        painter.setFont(font)
        painter.setPen(INK if is_current else WOOD)
        number = f"{index.row() + 1:02d}"
        number_area = plate.adjusted(9, 0, 0, 0)
        painter.drawText(number_area, Qt.AlignmentFlag.AlignVCenter, number)
        name_left = 9 + painter.fontMetrics().horizontalAdvance(number) + 12

        font.setPixelSize(15)
        damaged = bool(index.data(DAMAGED_ROLE))
        font.setStrikeOut(damaged)
        painter.setFont(font)
        painter.setPen(WOOD if damaged else INK)
        name_area = plate.adjusted(name_left, 0, -8, 0)
        name = painter.fontMetrics().elidedText(
            index.data(), Qt.TextElideMode.ElideRight, int(name_area.width())
        )
        painter.drawText(name_area, Qt.AlignmentFlag.AlignVCenter, name)
        painter.restore()
