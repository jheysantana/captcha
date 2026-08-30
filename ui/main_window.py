from __future__ import annotations

from pathlib import Path

try:
    import customtkinter as ctk
except ModuleNotFoundError:  # pragma: no cover
    import tkinter as tk

    class _FallbackCTk(tk.Tk):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)

    ctk = type("CustomTkNamespace", (), {"CTk": _FallbackCTk})()


class MainWindow(ctk.CTk):
    """Main UI entry point for the highlight generation app."""

    def __init__(self) -> None:
        super().__init__()
        self.title("CS-AutoFrag")
        self.geometry("1200x760")
        self.minsize(960, 620)

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self._build_layout()

    def _build_layout(self) -> None:
        self.label = ctk.CTkLabel(self, text="CS-AutoFrag | Demo + Music -> Highlight")
        self.label.pack(padx=20, pady=(20, 10), fill="x")

        self.button = ctk.CTkButton(self, text="Select demo", command=self._dummy_action)
        self.button.pack(padx=20, pady=10, fill="x")

    def _dummy_action(self) -> None:
        self.label.configure(text="Scaffold ready. Connect pipeline here.")


if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()
