import tkinter as tk
from tkinter import ttk
from theorems.theorem import get_all_theorems
from proof import prove_theorem


class App:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Inferenta predicativa prin rationament inainte")
        self.root.geometry("950x640")
        self.teoreme = get_all_theorems()

        # Bara de sus: selectie teorema, butoane de baza si status
        top = ttk.Frame(root, padding=8)
        top.pack(fill="x")

        ttk.Label(top, text="Teorema:").pack(side="left")
        self.combo = ttk.Combobox(
            top,
            state="readonly",
            width=38,
            values=[t.name + "   :   " + t.statement for t in self.teoreme],
        )
        self.combo.current(0)
        self.combo.bind("<<ComboboxSelected>>", self.on_select)
        self.combo.pack(side="left", padx=6)

        ttk.Button(top, text="Demonstreaza", command=self.on_run).pack(side="left", padx=3)
        ttk.Button(top, text="Sterge", command=self.on_clear).pack(side="left", padx=3)

        self.status = ttk.Label(top, text="")
        self.status.pack(side="right")

        # Zona de text cu bare de derulare
        frame = ttk.Frame(root, padding=(8, 0, 8, 8))
        frame.pack(fill="both", expand=True)
        self.text = tk.Text(frame, wrap="none", font=("Courier New", 10))
        scroll_y = ttk.Scrollbar(frame, orient="vertical", command=self.text.yview)
        scroll_x = ttk.Scrollbar(frame, orient="horizontal", command=self.text.xview)
        self.text.configure(
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set,
            state="disabled",
        )
        scroll_y.pack(side="right", fill="y")
        scroll_x.pack(side="bottom", fill="x")
        self.text.pack(side="left", fill="both", expand=True)

    def clear_text(self) -> None:
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        self.text.configure(state="disabled")

    def show_result(self, ok: bool) -> None:
        if ok:
            self.status.configure(text="DEMONSTRATA", foreground="green")
        else:
            self.status.configure(text="NEDEMONSTRATA", foreground="red")

    def on_run(self) -> None:
        theorem = self.teoreme[self.combo.current()]
        lines, ok = prove_theorem(theorem)
        self.clear_text()
        self.text.configure(state="normal")
        self.text.insert("1.0", "\n".join(lines))
        self.text.configure(state="disabled")
        self.show_result(ok)

    def on_select(self, event=None) -> None:
        self.on_clear()

    def on_clear(self) -> None:
        self.clear_text()
        self.status.configure(text="", foreground="black")


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()