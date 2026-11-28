import os
import tkinter as tk

from converter import is_binary_string, is_decimal_string
from game_logic import GameSession, LEVELS


MIDNIGHT = "#0B1122"
PANEL = "#111C32"
CYAN = "#35D9F2"
VIOLET = "#9862F5"
MAGENTA = "#E85DDF"
TEXT = "#EAF2FF"
MUTED = "#AFC2D9"
SUCCESS = "#55E6A5"
WARNING = "#FFCC66"


class ByteQuestApp:
    def __init__(self, root):
        self.root = root
        self.root.title("BYTEQUEST-KELOMPOK12")
        self.root.geometry("1000x562")
        self.root.resizable(False, False)
        self.root.configure(bg=MIDNIGHT)
        self.current_frame = None
        self.current_level = None
        self.unlocked_level = 1
        self.session = None
        self.menu_background_source = None
        self.menu_background = None
        self.menu_background_widget = None
        self._load_menu_background()
        self.show_main_menu()

    def _load_menu_background(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        image_path = os.path.join(base_dir, "assets", "menu_background.png")
        try:
            self.menu_background_source = tk.PhotoImage(file=image_path)
            self.menu_background = self.menu_background_source
        except (tk.TclError, OSError) as error:
            self.menu_background_source = None
            self.menu_background = None
            print("Background menu tidak dapat dimuat:", error)

    def clear_screen(self, background=MIDNIGHT):
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = tk.Frame(self.root, bg=background)
        self.current_frame.pack(fill="both", expand=True)
        self.menu_background_widget = None
        if self.menu_background is not None:
            self.menu_background_widget = tk.Label(
                self.current_frame, image=self.menu_background, bg=background, bd=0
            )
            self.menu_background_widget.place(x=0, y=0, relwidth=1, relheight=1)
            self.menu_background_widget.lower()
        return self.current_frame

    def _button(self, parent, text, command, primary=False, width=24, state="normal"):
        color = CYAN if primary else VIOLET
        foreground = MIDNIGHT if primary else TEXT
        return tk.Button(
            parent, text=text, command=command, width=width,
            bg=color, fg=foreground, activebackground=MAGENTA,
            activeforeground=TEXT, disabledforeground=MUTED,
            relief="flat", bd=0,
            font=("TkDefaultFont", 12, "bold"), padx=12, pady=10,
            cursor="hand2" if state == "normal" else "arrow", state=state,
        )

    def show_main_menu(self):
        frame = self.clear_screen(MIDNIGHT)
        parent = tk.Frame(frame, bg=MIDNIGHT)
        parent.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(parent, text="BYTEQUEST-KELOMPOK12", bg="#0B1122", fg=CYAN,
                 font=("TkDefaultFont", 28, "bold"), padx=18, pady=8).pack(pady=(18, 0))
        tk.Label(parent, text="The Binary Adventure", bg="#0B1122", fg=MUTED,
                 font=("TkDefaultFont", 14, "italic")).pack(pady=(0, 14))
        self._button(parent, "MULAI PETUALANGAN", self.show_level_menu, True, 25).pack(pady=7)
        self._button(parent, "CARA BERMAIN", self.show_how_to_play, False, 25).pack(pady=7)
        self._button(parent, "KELUAR", self.root.destroy, False, 25).pack(pady=(7, 18))

    def show_how_to_play(self):
        help_window = tk.Toplevel(self.root)
        help_window.title("Cara Bermain - BYTEQUEST-KELOMPOK12")
        help_window.configure(bg=MIDNIGHT)
        help_window.resizable(False, False)
        help_window.transient(self.root)
        help_window.grab_set()
        message = (
            "• Setiap level nantinya terdiri dari 10 soal: 5 desimal ke biner dan 5 biner ke desimal.\n\n"
            "• Kalau benar dapat 10 poin; Kalau salah 0 poin tapi kamu masih bisa lanjut kok :>.\n\n"
            "• Jawaban biner cuma boleh berisi 0 dan 1 yaa. Jawaban desimal boleh berisi angka 0-9.\n\n"
            "• Isian kosong atau format yang salah ngga akan menghabiskan soal.\n\n"
            "• Selesaikan semua 10 soal untuk membuka level berikutnya. Buat sekarang, nilai minimum tidak diperlukan."
        )
        tk.Label(help_window, text="Cara Bermain", bg=MIDNIGHT, fg=CYAN,
                 font=("TkDefaultFont", 18, "bold")).pack(padx=24, pady=(22, 10))
        tk.Label(help_window, text=message, bg=PANEL, fg=TEXT, justify="left",
                 wraplength=500, font=("TkDefaultFont", 11), padx=20, pady=16).pack(padx=22, pady=8)
        self._button(help_window, "Tutup", help_window.destroy, True, 14).pack(pady=(8, 20))
        help_window.update_idletasks()
        help_window.geometry(f"{help_window.winfo_reqwidth()}x{help_window.winfo_reqheight()}+{self.root.winfo_x()+170}+{self.root.winfo_y()+95}")

    def show_level_menu(self):
        frame = self.clear_screen()
        tk.Label(frame, text="Pilih level yang pengen kamu mainin!", bg=MIDNIGHT,
                 fg=CYAN, font=("TkDefaultFont", 23, "bold")).pack(pady=(28, 20))
        cards = tk.Frame(frame, bg=MIDNIGHT)
        cards.pack(pady=5)
        for level, details in LEVELS.items():
            unlocked = level <= self.unlocked_level
            card = tk.Frame(cards, bg=PANEL, highlightbackground=CYAN if unlocked else VIOLET,
                            highlightthickness=2, width=280, height=250)
            card.grid(row=0, column=level - 1, padx=12)
            card.pack_propagate(False)
            tk.Label(card, text=f"Level {level}", bg=PANEL, fg=CYAN,
                     font=("TkDefaultFont", 17, "bold")).pack(pady=(16, 4))
            tk.Label(card, text=details["name"], bg=PANEL, fg=TEXT,
                     font=("TkDefaultFont", 15, "bold")).pack(pady=3)
            tk.Label(card, text=f"Rentang: 0-{details['max_number']}", bg=PANEL,
                     fg=MUTED, font=("TkDefaultFont", 11)).pack(pady=4)
            if unlocked:
                tk.Label(card, text="TERBUKA", bg=PANEL, fg=SUCCESS,
                         font=("TkDefaultFont", 11, "bold")).pack(pady=(3, 8))
                self._button(card, "Mainkan", lambda selected=level: self.start_level(selected), True, 16).pack()
            else:
                self.draw_lock_icon(card)
                tk.Label(card, text="Selesaikan level sebelumnya dulu dong.", bg=PANEL,
                         fg=WARNING, wraplength=230, font=("TkDefaultFont", 10)).pack(pady=(2, 5))
                self._button(card, "Terkunci", lambda: None, False, 16, state="disabled").pack()
        self._button(frame, "KEMBALI KE MENU", self.show_main_menu, False, 20).pack(pady=22)

    def draw_lock_icon(self, parent):
        canvas = tk.Canvas(parent, width=54, height=50, bg=PANEL, highlightthickness=0)
        canvas.pack(pady=3)
        canvas.create_rectangle(13, 20, 41, 44, fill=VIOLET, outline=CYAN, width=2)
        canvas.create_rectangle(19, 10, 35, 26, outline=CYAN, width=4)
        canvas.create_rectangle(25, 29, 29, 35, fill=TEXT, outline=TEXT)

    def start_level(self, level):
        if level > self.unlocked_level or level not in LEVELS:
            return
        self.current_level = level
        self.session = GameSession(level)
        self.show_game_screen()

    def show_game_screen(self):
        frame = self.clear_screen()
        header = tk.Frame(frame, bg=MIDNIGHT)
        header.pack(fill="x", padx=42, pady=(24, 14))
        question = self.session.get_current_question()
        tk.Label(header, text=f"Level: {self.session.level_name}", bg=MIDNIGHT,
                 fg=CYAN, font=("TkDefaultFont", 16, "bold")).pack(side="left")
        tk.Label(header, text=f"Soal {self.session.current_index + 1} dari 10",
                 bg=MIDNIGHT, fg=TEXT, font=("TkDefaultFont", 14)).pack(side="left", padx=38)
        self.score_label = tk.Label(header, text=f"Skor: {self.session.score}/100",
                                    bg=MIDNIGHT, fg=TEXT, font=("TkDefaultFont", 14, "bold"))
        self.score_label.pack(side="right")

        panel = tk.Frame(frame, bg=PANEL, highlightbackground=VIOLET, highlightthickness=2)
        panel.pack(fill="both", expand=True, padx=115, pady=8)
        tk.Label(panel, text=question.prompt, bg=PANEL, fg=TEXT,
                 font=("TkDefaultFont", 17, "bold")).pack(pady=(26, 12))
        tk.Label(panel, text=str(question.display_value), bg=PANEL, fg=CYAN,
                 font=("TkDefaultFont", 30, "bold")).pack(pady=8)
        tk.Label(panel, text="Masukkan jawaban kamu", bg=PANEL, fg=MUTED,
                 font=("TkDefaultFont", 11)).pack(pady=(8, 5))
        self.answer_entry = tk.Entry(panel, justify="center", font=("TkDefaultFont", 18),
                                     width=24, bg="#EAF2FF", fg=MIDNIGHT,
                                     insertbackground=MIDNIGHT)
        self.answer_entry.pack(pady=4)
        self.answer_entry.bind("<Return>", lambda event: self.submit_answer())
        self.feedback_label = tk.Label(panel, text="", bg=PANEL, fg=WARNING,
                                       font=("TkDefaultFont", 11, "bold"), wraplength=700)
        self.feedback_label.pack(pady=8)
        actions = tk.Frame(panel, bg=PANEL)
        actions.pack(pady=(0, 18))
        self.check_button = self._button(actions, "PERIKSA JAWABAN", self.submit_answer, True, 20)
        self.check_button.pack(side="left", padx=8)
        self.next_button = self._button(actions, "SOAL BERIKUTNYA", self.advance_question, False, 20, state="disabled")
        self.next_button.pack(side="left", padx=8)

    def submit_answer(self):
        if self.session.answered_current:
            return
        answer = self.answer_entry.get().strip()
        if not answer:
            self.feedback_label.configure(text="Mas soal ini belum dijawab :D", fg=WARNING)
            return

        question = self.session.get_current_question()
        if question.direction == "decimal_to_binary":
            if not is_binary_string(answer):
                self.feedback_label.configure(text="Jawaban biner cuma boleh berisi 0 dan 1.", fg=WARNING)
                return
        elif not is_decimal_string(answer):
            self.feedback_label.configure(text="Masukkan angka desimal bulat dong.", fg=WARNING)
            return

        is_correct = self.session.check_answer(answer)
        if is_correct:
            self.feedback_label.configure(text="Yeyy kamu benar. +10 poin.", fg=SUCCESS)
        else:
            self.feedback_label.configure(
                text=f"ckckck Masih salah nih... Jawaban yang benar: {question.correct_answer}.", fg=WARNING
            )
        self.score_label.configure(text=f"Skor: {self.session.score}/100")
        self.answer_entry.configure(state="disabled")
        self.check_button.configure(state="disabled")
        self.next_button.configure(text="LIHAT HASIL" if self.session.current_index == 9 else "SOAL BERIKUTNYA",
                                   state="normal")

    def advance_question(self):
        if not self.session.answered_current:
            return
        if self.session.current_index == 9:
            self.session.next_question()
            self.show_result_screen()
            return
        self.session.next_question()
        self.show_game_screen()

    def show_result_screen(self):
        if not self.session.is_finished():
            return
        if self.current_level < 3:
            self.unlocked_level = max(self.unlocked_level, self.current_level + 1)
        result = self.session.get_result()
        frame = self.clear_screen()
        tk.Label(frame, text="Petualangan Selesai!", bg=MIDNIGHT, fg=CYAN,
                 font=("TkDefaultFont", 25, "bold")).pack(pady=(25, 10))
        panel = tk.Frame(frame, bg=PANEL, highlightbackground=VIOLET, highlightthickness=2)
        panel.pack(padx=220, fill="x", pady=6)
        summary = (
            f"Level: {result['level_name']}\n"
            f"Skor: {result['score']}/100\n"
            f"Benar: {result['correct_count']}    Salah: {result['wrong_count']}\n"
            f"Persentase benar: {result['percentage']:.0f}%\n\n"
            f"Predikat: {result['predicate']}"
        )
        tk.Label(panel, text=summary, bg=PANEL, fg=TEXT, justify="center",
                 font=("TkDefaultFont", 15, "bold"), pady=14).pack()
        if self.current_level == 3:
            progress_message = "Keren! Semua level sudah selesai!"
        else:
            progress_message = f"Level {self.current_level + 1} - {LEVELS[self.current_level + 1]['name']} sekarang terbuka!"
        tk.Label(frame, text=progress_message, bg=MIDNIGHT, fg=SUCCESS,
                 font=("TkDefaultFont", 13, "bold")).pack(pady=13)
        actions = tk.Frame(frame, bg=MIDNIGHT)
        actions.pack(pady=6)
        self._button(actions, "MAIN LAGI", lambda: self.start_level(self.current_level), True, 18).pack(side="left", padx=8)
        self._button(actions, "MENU UTAMA", self.show_main_menu, False, 18).pack(side="left", padx=8)