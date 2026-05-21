import tkinter as tk
from tkinter import font as tkfont


BOTONES = [
    ["7", "8", "9", "Del", "C"],
    ["4", "5", "6", "*",   "/"],
    ["1", "2", "3", "+",   "-"],
    ["0", ",", "=", "Asc", "Des"],
]

COLOR = {
    "num":  {"bg": "#ffffff", "fg": "#1a1a18", "hover": "#f0f0f0"},
    "op":   {"bg": "#ffffff", "fg": "#1a1a18", "hover": "#f0f0f0"},
    "eq":   {"bg": "#ffffff", "fg": "#1a1a18", "hover": "#f0f0f0"},
    "util": {"bg": "#ffffff", "fg": "#1a1a18", "hover": "#f0f0f0"},
    "sort": {"bg": "#ffffff", "fg": "#1a1a18", "hover": "#f0f0f0"},
}
 
def _tipo(t: str) -> str:
    if t in ("=",):          return "eq"
    if t in ("Asc", "Des"):  return "sort"
    if t in ("C", "Del"):    return "util"
    if t in ("+", "-", "*", "/"): return "op"
    return "num"
 
 
class View (tk. Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora de Fracciones")
        self.geometry("320x500")
        self._build()
 
    def _build(self):
        pad = dict(padx=16, pady=8)
 
        # Encabezado 
        header = tk.Frame(self, bg="#ffffff")
        header.pack(fill="x", **pad)
 
        #Display (Entrada y resultado)
        disp_frame = tk.Frame(self, bg="#ffffff")
        disp_frame.pack(fill="x", padx=16, pady=(4, 8))
 
        self.display = tk.Entry(
            disp_frame,
            font=("Arial", 20),
            justify="right",
            bd=0, relief="flat",
            bg="#ffffff", fg="#1a1a18",
            insertbackground="#1a1a18",
            highlightthickness=1,
            highlightbackground="#e0ddd8",
            highlightcolor="#c8c5bf",
        )
        self.display.pack(fill="x", ipady=10, ipadx=10)
 
        # Grid de botones (grid_frame) 
        self.grid_frame = tk.Frame(self, bg="#ffffff", padx=16, pady=4)
        self.grid_frame.pack(fill="both", expand=True, padx=0, pady=(0, 12))
 
        btn_font = tkfont.Font(family="Arial", size=14)
 
        for row_idx, row in enumerate(BOTONES):
            for col_idx, texto in enumerate(row):
                tipo  = _tipo(texto)
                color = COLOR[tipo]
 
                btn = tk.Button(
                    self.grid_frame,
                    text=texto,
                    font=btn_font,
                    width=4, height=2,
                    bd=1, relief="flat", cursor="hand2",
                    bg=color["bg"], fg=color["fg"],
                    activebackground=color["hover"],
                    activeforeground=color["fg"],
                )
                btn.grid(
                    row=row_idx, column=col_idx,
                    padx=2, pady=2, sticky="nsew",
                )
                self.grid_frame.columnconfigure(col_idx, weight=1)
            self.grid_frame.rowconfigure(row_idx, weight=1)
 
