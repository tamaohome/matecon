from PySide6.QtCore import Signal
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import QMenuBar


class MainMenuBar(QMenuBar):
    """メインメニューバークラス"""

    # シグナル定義
    closeRequested = Signal()
    settingsRequested = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_menus()

    def _setup_menus(self):
        """メニューと項目を設定"""

        # ファイル
        menu_file = self.addMenu("ファイル")

        self._action_close = QAction("閉じる", self)
        self._action_close.setShortcut(QKeySequence("Ctrl+W"))
        self._action_close.triggered.connect(self.closeRequested.emit)
        menu_file.addAction(self._action_close)

        # ツール
        menu_tools = self.addMenu("ツール")

        self._action_settings = QAction("環境設定...", self)
        self._action_settings.setShortcut(QKeySequence("Ctrl+,"))
        self._action_settings.triggered.connect(self.settingsRequested.emit)
        menu_tools.addAction(self._action_settings)
