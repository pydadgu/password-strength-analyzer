"""Desktop GUI for the educational password strength analyzer."""
import argparse
import tkinter as tk
from tkinter import font

from analyzer import analyze_password

VERSION = "1.2.0"
DEMO_PASSWORD = "K9#mT2@vL8$xR4!p"  # Public fictional example only.
BG = "#0a100d"
PANEL = "#111b16"
LINE = "#254437"
GREEN = "#20df79"
TEXT = "#e0eae3"
MUTED = "#9baea2"
AMBER = "#f4c568"
COLORS = {"WEAK": "#ff7777", "MEDIUM": AMBER,
          "STRONG": "#57d9df", "VERY STRONG": GREEN}


def evaluate(password):
    """Translate the existing analysis rules into a display report."""
    score, strength, suggestions = analyze_password(password)
    diversity = sum((any(c.isupper() for c in password),
                     any(c.islower() for c in password),
                     any(c.isdigit() for c in password),
                     any(not c.isalnum() and not c.isspace() for c in password)))
    checks = [
        ("Length / 15+ characters", len(password) >= 15),
        ("Character diversity", f"{diversity}/4 TYPES"),
        ("Common password check", "Avoid common passwords." not in suggestions),
        ("Predictable word check", "Avoid predictable words." not in suggestions),
        ("Repeated pattern check", "Avoid repeated patterns." not in suggestions),
        ("Sequence detection", "Avoid predictable sequences." not in suggestions),
    ]
    return score, strength, suggestions, checks


class App:
    def __init__(self, root):
        self.root = root
        root.title(f"PYDADGU | Password Strength Analyzer {VERSION}")
        root.configure(bg=BG)
        root.resizable(False, False)
        self.width, self.height = 760, 692
        root.geometry(f"{self.width}x{self.height}")
        available = font.families(root)
        self.face = "Segoe UI" if "Segoe UI" in available else "DejaVu Sans"
        self.mono = "Consolas" if "Consolas" in available else "DejaVu Sans Mono"
        self.canvas = tk.Canvas(root, width=self.width, height=self.height,
                                bg=BG, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.draw_static()

        self.entry = tk.Entry(root, show="\u2022", font=(self.mono, -16),
                              bg=PANEL, fg=TEXT, insertbackground=GREEN,
                              relief="flat", highlightthickness=1,
                              highlightbackground=LINE, highlightcolor=GREEN,
                              exportselection=False)
        # Do not provide copy/cut or selection export for the secret input.
        for sequence in ("<<Copy>>", "<<Cut>>", "<Control-c>", "<Control-x>"):
            self.entry.bind(sequence, lambda event: "break")
        self.canvas.create_window(30, 239, anchor="nw", window=self.entry,
                                  width=455, height=37)
        self.button("ANALYZE", self.analyze, 497, 239, 124, GREEN, BG)
        self.button("DEMO", self.demo, 631, 239, 99, PANEL, GREEN)
        self.entry.bind("<Return>", lambda event: self.analyze())
        root.bind("<Escape>", lambda event: self.clear())
        self.button("CLEAR", self.clear, 644, 643, 86, PANEL, MUTED, height=30)
        self.empty_report()
        self.entry.focus_set()

    def text(self, x, y, value, size=11, color=TEXT, anchor="w", bold=False,
             mono=False, tag="static", width=0):
        return self.canvas.create_text(
            x, y, text=value, anchor=anchor, fill=color,
            font=(self.mono if mono else self.face, -round(size * 4 / 3), "bold" if bold else "normal"),
            tags=(tag,), width=width)

    def line(self, y):
        self.canvas.create_line(30, y, 730, y, fill=LINE)

    def button(self, label, command, x, y, width, bg, fg, height=37):
        button = tk.Button(self.root, text=label, command=command,
                           font=(self.face, -12, "bold"), bg=bg, fg=fg,
                           activebackground=LINE, activeforeground=TEXT,
                           relief="flat", bd=0, cursor="hand2",
                           highlightthickness=0, takefocus=True)
        self.canvas.create_window(x, y, anchor="nw", window=button,
                                  width=width, height=height)

    def draw_static(self):
        c = self.canvas
        self.text(30, 25, "PYDADGU / SECURITY TOOLS", 10, GREEN, bold=True, mono=True)
        self.text(730, 25, "v" + VERSION + "  /  LOCAL", 10, MUTED, "e", mono=True)
        self.line(43)
        # Vector shield and padlock drawn directly on the Canvas.
        c.create_line(46, 112, 264, 112, 292, 88, fill="#177e47", width=2)
        c.create_line(714, 112, 496, 112, 468, 88, fill="#177e47", width=2)
        c.create_line(88, 143, 263, 143, 287, 164, fill="#145f37", width=2)
        c.create_line(672, 143, 497, 143, 473, 164, fill="#145f37", width=2)
        c.create_polygon(380, 57, 439, 79, 439, 118, 432, 141, 414, 161,
                         380, 181, 346, 161, 328, 141, 321, 118, 321, 79,
                         fill=BG, outline=GREEN, width=3, joinstyle="round")
        c.create_polygon(380, 69, 428, 87, 428, 118, 421, 136, 407, 152,
                         380, 168, 353, 152, 339, 136, 332, 118, 332, 87,
                         fill="", outline="#166438", width=2, joinstyle="round")
        c.create_arc(365, 90, 395, 124, start=0, extent=180,
                     style="arc", outline=GREEN, width=3)
        c.create_line(365, 107, 365, 119, fill=GREEN, width=3)
        c.create_line(395, 107, 395, 119, fill=GREEN, width=3)
        c.create_rectangle(357, 119, 403, 148, outline=GREEN, width=3)
        c.create_oval(377, 127, 383, 133, outline=GREEN, width=2)
        c.create_line(380, 133, 380, 140, fill=GREEN, width=2)
        self.text(380, 194, "P Y D A D G U", 12, GREEN, "center", True, True)
        self.text(380, 214, "PASSWORD STRENGTH ANALYZER", 13, TEXT, "center", True)
        self.text(30, 230, "FICTIONAL PASSWORD / HIDDEN INPUT", 8, MUTED, bold=True, mono=True)
        self.line(287)
        self.text(30, 306, "01 / ANALYSIS REPORT", 11, GREEN, bold=True, mono=True)
        self.text(730, 306, "RULE-BASED CHECKS", 9, MUTED, "e", mono=True)
        self.line(461)
        self.text(30, 480, "02 / SECURITY SCORE", 11, GREEN, bold=True, mono=True)
        self.text(30, 565, "03 / RECOMMENDATIONS", 11, GREEN, bold=True, mono=True)
        self.line(554)
        self.line(637)
        self.text(30, 652, "LOCAL ANALYSIS / No intentional storage or transmission", 9, MUTED)
        self.text(30, 669, "Educational heuristic. A high score is not a security guarantee.", 9, MUTED)

    def empty_report(self, message="Enter a fictional password or select DEMO."):
        self.canvas.delete("result")
        labels = ["Length / 15+ characters", "Character diversity", "Common password check",
                  "Predictable word check", "Repeated pattern check", "Sequence detection"]
        for index, label in enumerate(labels):
            self.text(30, 331 + index * 23, label, tag="result")
            self.text(730, 331 + index * 23, "--", 10, MUTED, "e", mono=True, tag="result")
        self.text(730, 480, "-- / 100", 15, MUTED, "e", True, True, "result")
        self.canvas.create_rectangle(30, 504, 730, 513, fill=PANEL, outline=LINE, tags="result")
        self.text(380, 536, "AWAITING INPUT", 12, MUTED, "center", True, True, "result")
        self.text(30, 598, message, 10, MUTED, tag="result", width=690)

    def render_report(self, password, demo=False):
        score, strength, suggestions, checks = evaluate(password)
        self.canvas.delete("result")
        for index, (label, passed) in enumerate(checks):
            y = 331 + index * 23
            self.text(30, y, label, tag="result")
            if isinstance(passed, str):
                status, color = passed, MUTED
            else:
                status, color = ("PASS", GREEN) if passed else ("FLAG", AMBER)
            self.text(730, y, status, 10, color, "e", True, True, "result")
        color = COLORS.get(strength, TEXT)
        self.text(730, 480, f"{score:02d} / 100", 15, color, "e", True, True, "result")
        self.canvas.create_rectangle(30, 504, 730, 513, fill=PANEL, outline=LINE, tags="result")
        if score:
            self.canvas.create_rectangle(30, 504, 30 + 7 * score, 513,
                                         fill=color, outline="", tags="result")
        self.text(380, 536, strength, 13, color, "center", True, True, "result")
        # Two columns fit every recommendation generated by the existing engine.
        if suggestions:
            for index, suggestion in enumerate(suggestions):
                x = 30 + (index % 2) * 350
                y = 585 + (index // 2) * 16
                self.text(x, y, "- " + suggestion, 9, AMBER, tag="result", width=345)
        else:
            self.text(30, 587, "No issues flagged by the current rules.", 10, GREEN, tag="result")
        if demo:
            self.text(730, 565, "DEMO / FICTIONAL SAMPLE", 8, MUTED, "e", mono=True, tag="result")

    def analyze(self):
        password = self.entry.get()
        self.entry.delete(0, tk.END)
        if not password:
            self.empty_report("Password cannot be empty. Enter a fictional example.")
            self.entry.focus_set()
            return
        self.render_report(password)
        self.entry.focus_set()

    def demo(self):
        self.entry.delete(0, tk.END)
        self.render_report(DEMO_PASSWORD, demo=True)

    def clear(self):
        self.entry.delete(0, tk.END)
        self.empty_report()
        self.entry.focus_set()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="Show a fictional sample report")
    args = parser.parse_args()
    root = tk.Tk()
    app = App(root)
    if args.demo:
        app.demo()
    root.mainloop()


if __name__ == "__main__":
    main()
