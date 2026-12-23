"""Thread-safe error reporting for the GUI host."""

from __future__ import annotations

import traceback
from dataclasses import dataclass

from PyQt5.QtCore import QObject, pyqtSignal


@dataclass(frozen=True, slots=True)
class PluginError:
    """A user-visible plugin or application failure."""

    plugin: str
    phase: str
    message: str
    traceback_text: str


class ErrorReporter(QObject):
    """Emit failures safely across worker and GUI threads."""

    error_raised = pyqtSignal(object)

    def report(
        self,
        plugin: str,
        phase: str,
        error: BaseException,
        traceback_text: str | None = None,
    ) -> PluginError:
        """Build and emit an error notification.

        Args:
            plugin: Plugin or application name associated with the failure.
            phase: Lifecycle phase in which the failure occurred.
            error: Captured exception.
            traceback_text: Optional traceback supplied by ``sys.excepthook``.
        """
        details = traceback_text or traceback.format_exc()
        item = PluginError(plugin, phase, f"{type(error).__name__}: {error}", details)
        self.error_raised.emit(item)
        return item
