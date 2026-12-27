# src/pyhabitat/__init__.py

from __future__ import annotations

from typing import TYPE_CHECKING

from ._version import __version__

__all__ = [
    "__version__",
    # environment
    "on_termux",
    "on_freebsd",
    "on_linux",
    "on_pydroid",
    "on_android",
    "on_windows",
    "on_wsl",
    "on_macos",
    "on_chromeos_crostini",
    "on_ish_alpine",
    "as_pyinstaller",
    "as_frozen",
    "is_msix",
    "is_android_kivy",
    "in_repl",
    "interp_path",
    "get_interp_shebang",
    # console
    "is_likely_ci_or_non_interactive",
    "interactive_terminal_is_available",
    "can_spawn_shell",
    "user_darrin_deyoung",
    "is_running_in_uvicorn",
    "can_spawn_shell_lite",
    "safe_notify",
    # gui_elements
    "matplotlib_is_available_for_gui_plotting",
    "matplotlib_is_available_for_headless_image_export",
    "tkinter_is_available",
    "AppMode",
    "probe_app_mode_mgu",
    # web_check
    "web_browser_is_available",
    # file_character
    "is_elf",
    "is_pyz",
    "is_windows_portable_executable",
    "is_macos_executable",
    "is_pipx",
    "is_python_script",
    "is_in_git_repo",
    "read_magic_bytes",
    "check_executable_path",
    # system_info
    "SystemInfo",
    # reporting
    "report",
    # launch
    "edit_textfile",
    "show_system_explorer",
    "launch_file",
    "open_with_thunar",
    # web
    "launch_browser_after_http_poll",
    "launch_browser_now",
    "find_open_port",
    "browse_directory",
    "serve_directory",
    "serve_file",
]

if TYPE_CHECKING:
    from .environment import (as_frozen, as_pyinstaller, get_interp_shebang,
                              in_repl, interp_path, is_msix, on_android,
                              on_chromeos_crostini, on_freebsd, on_ish_alpine,
                              on_linux, on_macos, on_pydroid, on_termux,
                              on_windows, on_wsl)
    from .file_character import (check_executable_path, is_elf, is_in_git_repo,
                                 is_macos_executable, is_pipx,
                                 is_python_script, is_pyz,
                                 is_windows_portable_executable,
                                 read_magic_bytes)
    from .launch import (edit_textfile, launch_file, open_with_thunar,
                         show_system_explorer)

_ENVIRONMENT_EXPORTS = {
    "on_termux",
    "on_freebsd",
    "on_linux",
    "on_pydroid",
    "on_android",
    "on_windows",
    "on_wsl",
    "on_macos",
    "on_chromeos_crostini",
    "on_ish_alpine",
    "as_pyinstaller",
    "as_frozen",
    "is_msix",
    "in_repl",
    "interp_path",
    "get_interp_shebang",
}

_CONSOLE_EXPORTS = {
    "is_likely_ci_or_non_interactive",
    "interactive_terminal_is_available",
    "can_spawn_shell",
    "user_darrin_deyoung",
    "is_running_in_uvicorn",
    "can_spawn_shell_lite",
    "safe_notify",
}

_GUI_EXPORTS = {
    "matplotlib_is_available_for_gui_plotting",
    "matplotlib_is_available_for_headless_image_export",
    "tkinter_is_available",
    "AppMode",
    "probe_app_mode_mgu",
}

_WEB_CHECK = {
    "web_browser_is_available",
}

_FILE_CHARACTER_EXPORTS = {
    "is_elf",
    "is_pyz",
    "is_windows_portable_executable",
    "is_macos_executable",
    "is_pipx",
    "is_python_script",
    "is_in_git_repo",
    "read_magic_bytes",
    "check_executable_path",
}

_LAUNCH_EXPORTS = {
    "edit_textfile",
    "show_system_explorer",
    "launch_file",
    "open_with_thunar",
}

_WEB_EXPORTS = {
    "launch_browser_after_http_poll",
    "launch_browser_now",
    "find_open_port",
    "browse_directory",
    "serve_directory",
    "serve_file",
}

_ADAPTER_EXPORTS = {
    "is_android_kivy",
}

__all__ = sorted(
    {
        "__version__",
        *_ENVIRONMENT_EXPORTS,
        *_CONSOLE_EXPORTS,
        *_GUI_EXPORTS,
        *_WEB_CHECK,
        *_FILE_CHARACTER_EXPORTS,
        *_LAUNCH_EXPORTS,
        *_WEB_EXPORTS,
        *_ADAPTER_EXPORTS,
        *_SINGLE_EXPORTS,
    }
)


def __getattr__(name: str):

    if name in _ENVIRONMENT_EXPORTS:
        from . import environment

        value = getattr(environment, name)

    elif name in _CONSOLE_EXPORTS:
        from . import console

        value = getattr(console, name)

    elif name in _GUI_EXPORTS:
        from . import gui_elements

        value = getattr(gui_elements, name)

    elif name in _WEB_CHECK:
        from . import web_check

        value = getattr(web_check, name)

    elif name in _FILE_CHARACTER_EXPORTS:
        from . import file_character

        value = getattr(file_character, name)

    elif name == "SystemInfo":
        from .system_info import SystemInfo

        value = SystemInfo

    elif name == "report":
        from .reporting import report

        value = report

    elif name in _LAUNCH_EXPORTS:
        from . import launch

        value = getattr(launch, name)

    elif name in _WEB_EXPORTS:
        from . import web

        value = getattr(web, name)

    elif name in _ADAPTER_EXPORTS:
        from . import adapters

        value = getattr(adapters, name)

    else:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    # Cache resolved attribute for future lookups
    globals()[name] = value

    return value


def __dir__():
    return sorted(
        __all__
        + [
            "__all__",
            "__builtins__",
            "__cached__",
            "__doc__",
            "__file__",
            "__getattr__",
            "__loader__",
            "__name__",
            "__package__",
            "__path__",
            "__spec__",
        ]
    )
