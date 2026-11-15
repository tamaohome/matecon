import pytest

from matecon.gui.menubar import MainMenuBar


@pytest.fixture
def menubar(qtbot):
    bar = MainMenuBar()
    qtbot.addWidget(bar)
    return bar


def test_close_action_has_ctrl_w(menubar):
    assert menubar._action_close.text() == "閉じる"
    assert menubar._action_close.shortcut().toString() == "Ctrl+W"


def test_settings_action_has_ctrl_comma(menubar):
    assert menubar._action_settings.text() == "環境設定..."
    assert menubar._action_settings.shortcut().toString() == "Ctrl+,"


def test_close_action_emits_close_requested(qtbot, menubar):
    with qtbot.waitSignal(menubar.closeRequested, timeout=1000):
        menubar._action_close.trigger()


def test_settings_action_emits_settings_requested(qtbot, menubar):
    with qtbot.waitSignal(menubar.settingsRequested, timeout=1000):
        menubar._action_settings.trigger()
