import tkinter as tk
from tkinter import ttk
from theorems import get_all_theorems
from proof import prove_theorem


class App:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Inferenta predicativa prin rationament inainte")
        self.root.geometry("950x640")
        self.teoreme = get_all_theorems()

        self.lines = []
        self.pos = 0
        self.ok = False
        self.job = None
        self.steps_shown = 0
        self.steps_total = 0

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
        ttk.Button(top, text="Pas", command=self.on_step).pack(side="left", padx=3)
        ttk.Button(top, text="Sari la final", command=self.on_skip).pack(side="left", padx=3)
        ttk.Button(top, text="Sterge", command=self.on_clear).pack(side="left", padx=3)

        self.status = ttk.Label(top, text="")
        self.status.pack(side="right")

        speed_frame = ttk.Frame(root, padding=(8, 0, 8, 4))
        speed_frame.pack(fill="x")
        ttk.Label(speed_frame, text="Pauza intre pasi (ms), pentru Demonstreaza:").pack(side="left")
        self.speed = tk.Scale(
            speed_frame,
            from_=0,
            to=2000,
            resolution=50,
            orient="horizontal",
            length=250,
        )
        self.speed.set(500)
        self.speed.pack(side="left", padx=6)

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

    def show_result(self) -> None:
        if self.ok:
            self.status.configure(text="DEMONSTRATA", foreground="green")
        else:
            self.status.configure(text="NEDEMONSTRATA", foreground="red")

    def append_line(self, line: str) -> None:
        self.text.configure(state="normal")
        self.text.insert("end", line + "\n")
        self.text.see("end")
        self.text.configure(state="disabled")

    def is_step(self, line: str) -> bool:
        return "(runda" in line

    def show_line(self, line: str) -> None:
        self.append_line(line)
        if self.is_step(line):
            self.steps_shown += 1
            self.status.configure(
                text="pas " + str(self.steps_shown) + "/" + str(self.steps_total),
                foreground="black",
            )
    def cancel_job(self) -> None:
        if self.job is not None:
            self.root.after_cancel(self.job)
            self.job = None

    def load_theorem(self) -> None:
        theorem = self.teoreme[self.combo.current()]
        self.lines, self.ok = prove_theorem(theorem)
        self.pos = 0
        self.steps_shown = 0
        self.steps_total = sum(1 for ln in self.lines if self.is_step(ln))
        self.clear_text()
        self.status.configure(text="", foreground="black")

    def steps_remaining(self) -> bool:
        for i in range(self.pos, len(self.lines)):
            if self.is_step(self.lines[i]):
                return True
        return False

    def show_next(self) -> None:
        self.job = None
        if self.pos >= len(self.lines):
            self.show_result()
            return
        line = self.lines[self.pos]
        self.pos += 1
        self.show_line(line)
        if self.is_step(line):
            delay = int(self.speed.get())
        else:
            delay = 1
        self.job = self.root.after(max(delay, 1), self.show_next)

    def on_run(self) -> None:
        self.cancel_job()
        self.load_theorem()
        self.show_next()

    def on_step(self) -> None:
        self.cancel_job()
        if len(self.lines) == 0:
            self.load_theorem()
        if self.pos >= len(self.lines):
            self.show_result()
            return
        while self.pos < len(self.lines):
            line = self.lines[self.pos]
            self.pos += 1
            self.show_line(line)
            if self.is_step(line):
                break
        if not self.steps_remaining():
            while self.pos < len(self.lines):
                self.show_line(self.lines[self.pos])
                self.pos += 1
            self.show_result()

    def on_skip(self) -> None:
        self.cancel_job()
        if len(self.lines) == 0:
            self.load_theorem()
        while self.pos < len(self.lines):
            self.show_line(self.lines[self.pos])
            self.pos += 1
        self.show_result()

    def on_select(self, event=None) -> None:
        self.on_clear()

    def on_clear(self) -> None:
        self.cancel_job()
        self.lines = []
        self.pos = 0
        self.steps_shown = 0
        self.steps_total = 0
        self.clear_text()
        self.status.configure(text="", foreground="black")
 

if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()