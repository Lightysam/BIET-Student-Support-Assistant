import math
import re
import threading
import tkinter as tk
import webbrowser
from tkinter import messagebox

from assistant import get_response, speak_response, listen_speech

# ==========================================================
#                 SETTINGS
# ==========================================================
PLACEHOLDER = "Type your question..."
SEM_PROMPT = "Which semester are you asking about? (2-8):"
MAP_URL = "https://www.google.com/maps/search/?api=1&query=BIET+Suri+Birbhum+West+Bengal"

BG = "#f1f5f9"
CARD = "#ffffff"
DARK = "#0f172a"
MUTED = "#64748b"
BLUE = "#2563eb"
GREEN = "#10b981"
GREY = "#94a3b8"
FONT = "Segoe UI"

TYPE_SPEED = 25       # ms between typed letters (lower = faster)

pending_question = None   # remembers a question while we wait for the semester
busy = False
listening = False
chat_version = 0          # changes on Clear so old typing animations stop
sem_version = 0           # same idea for the semester buttons


# ==========================================================
#                 ANIMATED BUTTON
# ==========================================================
def mix(c1, c2, t):
    """Blend two hex colours. t=0 -> c1, t=1 -> c2."""
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{int(x + (y - x) * t):02x}" for x, y in zip(a, b))


class AnimatedButton(tk.Label):
    """Flat button: fades on hover, 'presses' on click."""

    def __init__(self, parent, text, color, command, size=11, padx=18, pady=8):
        super().__init__(parent, text=text, bg=color, fg="white",
                         font=(FONT, size, "bold"), padx=padx, pady=pady,
                         cursor="hand2")
        self.color, self.command, self.enabled = color, command, True
        self._job = None
        self.bind("<Enter>", lambda e: self.enabled and self.fade(mix(self.color, "#000000", 0.15)))
        self.bind("<Leave>", lambda e: self.enabled and self.fade(self.color))
        self.bind("<ButtonPress-1>", self.on_press)
        self.bind("<ButtonRelease-1>", self.on_release)

    def fade(self, target, steps=6):
        if self._job:
            self.after_cancel(self._job)

        def step(i=1):
            if i > steps:
                return
            self.config(bg=mix(self.cget("bg"), target, i / steps))
            self._job = self.after(15, step, i + 1)

        step()

    def on_press(self, _):
        if self.enabled:
            self.config(bg=mix(self.color, "#000000", 0.3), pady=int(self.cget("pady")) + 1)

    def on_release(self, _):
        if self.enabled:
            self.config(pady=int(self.cget("pady")) - 1)
            self.fade(mix(self.color, "#000000", 0.15))
            self.command()

    def set_enabled(self, enabled):
        self.enabled = enabled
        self.config(cursor="hand2" if enabled else "arrow")
        self.fade(self.color if enabled else GREY)


# ==========================================================
#                 ANIMATION HELPERS
# ==========================================================
def fade_in_window(alpha=0.0):
    """Window smoothly appears when the app starts."""
    try:
        root.attributes("-alpha", min(alpha, 1.0))
        if alpha < 1.0:
            root.after(20, fade_in_window, alpha + 0.08)
    except tk.TclError:
        pass


def animate_dots(n=0):
    """'Thinking' -> 'Thinking.' -> 'Thinking..' -> ..."""
    if busy and not listening:
        base = status_label.cget("text").rstrip(".")
        status_label.config(text=base + "." * (n % 4))
    if busy:
        root.after(400, animate_dots, n + 1)


def pulse_mic(t=0.0):
    """Voice button gently glows while listening."""
    if listening:
        glow = (math.sin(t) + 1) / 2          # 0..1
        voice_btn.config(bg=mix(GREEN, "#a7f3d0", glow))
        root.after(40, pulse_mic, t + 0.3)


def type_text(text, i=0, version=0, done=None):
    """Typewriter effect for assistant replies. Calls done() when finished."""
    if version != chat_version:               # chat was cleared -> stop
        if done:
            done()
        return
    chat.config(state=tk.NORMAL)
    if i < len(text):
        chat.insert(tk.END, text[i:i + 2], "bot")
        chat.config(state=tk.DISABLED)
        chat.see(tk.END)
        chat.update_idletasks()               # force the screen to redraw now
        root.after(TYPE_SPEED, type_text, text, i + 2, version, done)
    else:
        chat.insert(tk.END, "\n", "bot")
        chat.insert(tk.END, "\n", "gap")
        chat.config(state=tk.DISABLED)
        chat.see(tk.END)
        if done:
            done()


# ==========================================================
#                 HELPERS
# ==========================================================
def set_status(text, color=BLUE):
    status_label.config(text=text, fg=color)


def set_busy(is_busy):
    """Lock buttons while working."""
    global busy
    busy = is_busy
    for b in (send_btn, voice_btn, clear_btn, map_btn, about_btn):
        b.set_enabled(not is_busy)
    if is_busy:
        animate_dots()


def add_message(text, is_user, done=None):
    """Display messages immediately."""
    text = text.strip()

    chat.config(state=tk.NORMAL)

    if is_user:
        chat.insert(tk.END, "🧑 You\n", "you_label")
        chat.insert(tk.END, text + "\n", "user")
        chat.insert(tk.END, "\n", "gap")
    else:
        chat.insert(tk.END, "🤖 Assistant\n", "bot_label")
        chat.insert(tk.END, text + "\n", "assistant")
        chat.insert(tk.END, "\n", "gap")

    chat.config(state=tk.DISABLED)
    chat.see(tk.END)

    if done:
        done()


def show_semesters(show):
    """Semester buttons pop in one after another."""
    global sem_version
    sem_version += 1
    for b in sem_buttons:
        b.pack_forget()
    if not show:
        sem_frame.pack_forget()
        return

    sem_frame.pack(fill=tk.X, pady=(0, 8), before=controls)
    version = sem_version

    def reveal(i=0):
        if version == sem_version and i < len(sem_buttons):
            sem_buttons[i].pack(side=tk.LEFT, padx=2)
            root.after(50, reveal, i + 1)

    reveal()


# ==========================================================
#                 CORE LOGIC (text + voice share this)
# ==========================================================
def ask(display_text, query=None):
    show_semesters(False)
    add_message(display_text, is_user=True)
    set_status("Thinking")
    set_busy(True)
    threading.Thread(target=worker, args=(query or display_text,), daemon=True).start()


def worker(text):

    global pending_question

    try:

        query = text

        if pending_question:
            if re.search(r"\b[2-8]\b", text) or "sem" in text.lower():
                query = f"{pending_question} semester {text}"

            pending_question = None

        response = get_response(query)

        if response == SEM_PROMPT:
            pending_question = query
            root.after(0, show_semesters, True)

        # Show assistant text immediately
        root.after(
            0,
            add_message,
            response,
            False
        )

        # Change status to Speaking
        root.after(
            0,
            set_status,
            "🔊 Speaking",
            GREEN
        )

        # Speak in separate thread
        def speak_and_finish():
            try:
                speak_response(response)
            finally:
                # Change to Ready AFTER voice finishes
                root.after(
                    0,
                    set_status,
                    "Ready",
                    MUTED
                )
                root.after(
                    0,
                    set_busy,
                    False
                )

        threading.Thread(
            target=speak_and_finish,
            daemon=True
        ).start()

    except Exception:
        root.after(
            0,
            add_message,
            "Sorry, something went wrong. Please try again.",
            False
        )

        root.after(
            0,
            set_status,
            "Ready",
            MUTED
        )

        root.after(
            0,
            set_busy,
            False
        )


def send_message():
    text = entry.get().strip()
    if not text or text == PLACEHOLDER:
        return
    entry.delete(0, tk.END)
    ask(text)


def select_semester(n):
    global pending_question
    if pending_question:
        query = f"{pending_question} semester {n}"
        pending_question = None
        ask(f"Semester {n}", query)


def start_voice_input():
    global listening

    listening = True

    # Immediately update GUI
    set_status("🎤 Listening...")
    root.update_idletasks()

    # Disable buttons while listening
    set_busy(True)

    # Start microphone in background
    threading.Thread(
        target=voice_worker,
        daemon=True
    ).start()


def voice_worker():
    try:
        text = listen_speech()
    except Exception:
        text = None
    root.after(0, voice_done, text)


def voice_done(text):
    global listening
    listening = False
    voice_btn.config(text="🎤 Voice")
    set_busy(False)
    if text:
        ask(text)
    else:
        set_status("Couldn't understand. Please try again.", "#ef4444")
        root.after(3000, set_status, "Ready", MUTED)


def clear_chat():
    global pending_question, chat_version
    pending_question = None
    chat_version += 1                         # stops any running typing animation
    show_semesters(False)
    chat.config(state=tk.NORMAL)
    chat.delete("1.0", tk.END)
    chat.config(state=tk.DISABLED)
    add_message("Hello! Welcome to the Student Support Assistant. "
                "How can I help you today?", is_user=False)
    set_status("Ready", MUTED)


def show_about():
    messagebox.showinfo("About", (
        "BIET Student Support Assistant\n\n"
        "Voice & text support system\n\n"
        "• Voice and text input\n"
        "• MySQL college database\n"
        "• Gemini AI fallback\n"
        "• Semester-wise exam info\n"
        "• Text-to-speech\n\n"
        "Built with Python, Tkinter, MySQL, Google Gemini,\n"
        "SpeechRecognition and pyttsx3"))


# ==========================================================
#                 WINDOW
# ==========================================================
root = tk.Tk()
root.title("BIET Student Support Assistant")
root.geometry("900x650")
root.minsize(750, 550)
root.configure(bg=BG)
try:
    root.attributes("-alpha", 0.0)            # start invisible, fade in later
except tk.TclError:
    pass

# ---------- Header ----------
header = tk.Frame(root, bg=DARK)
header.pack(fill=tk.X)

title_box = tk.Frame(header, bg=DARK)
title_box.pack(side=tk.LEFT, padx=20, pady=12)
tk.Label(title_box, text="🎓 BIET Student Support", font=(FONT, 16, "bold"),
         bg=DARK, fg="white").pack(anchor="w")
tk.Label(title_box, text="Voice & text AI assistant", font=(FONT, 9),
         bg=DARK, fg=GREY).pack(anchor="w")

clear_btn = AnimatedButton(header, "Clear", "#ef4444", clear_chat, size=9, padx=12, pady=5)
clear_btn.pack(side=tk.RIGHT, padx=(6, 20))
about_btn = AnimatedButton(header, "About", "#475569", show_about, size=9, padx=12, pady=5)
about_btn.pack(side=tk.RIGHT, padx=6)
map_btn = AnimatedButton(header, "📍 Map", "#f59e0b", lambda: webbrowser.open(MAP_URL),
                         size=9, padx=12, pady=5)
map_btn.pack(side=tk.RIGHT, padx=6)

# colourful accent line under the header
tk.Frame(root, bg=BLUE, height=3).pack(fill=tk.X)

# ---------- Bottom area ----------
bottom = tk.Frame(root, bg=BG)
bottom.pack(side=tk.BOTTOM, fill=tk.X, padx=20, pady=(0, 15))

status_label = tk.Label(bottom, text="Ready", font=(FONT, 9, "italic"), bg=BG, fg=MUTED)
status_label.pack(anchor="w", pady=(0, 4))

# semester picker (hidden until needed)
sem_frame = tk.Frame(bottom, bg=BG)
tk.Label(sem_frame, text="Select semester:", font=(FONT, 10, "bold"),
         bg=BG, fg=BLUE).pack(side=tk.LEFT, padx=(0, 6))
sem_buttons = [
    AnimatedButton(sem_frame, str(n), BLUE, lambda n=n: select_semester(n),
                   size=9, padx=10, pady=3)
    for n in range(2, 9)
]

# input row
controls = tk.Frame(bottom, bg=BG)
controls.pack(fill=tk.X)

entry_box = tk.Frame(controls, bg=CARD, highlightthickness=1, highlightbackground="#cbd5e1")
entry_box.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
entry = tk.Entry(entry_box, font=(FONT, 12), bg=CARD, fg=GREY, relief=tk.FLAT, bd=0)
entry.pack(fill=tk.X, padx=12, ipady=9)
entry.insert(0, PLACEHOLDER)


def focus_in(_):
    entry_box.config(highlightbackground=BLUE, highlightthickness=2)
    if entry.get() == PLACEHOLDER:
        entry.delete(0, tk.END)
        entry.config(fg=DARK)


def focus_out(_):
    entry_box.config(highlightbackground="#cbd5e1", highlightthickness=1)
    if not entry.get().strip():
        entry.insert(0, PLACEHOLDER)
        entry.config(fg=GREY)


entry.bind("<FocusIn>", focus_in)
entry.bind("<FocusOut>", focus_out)
entry.bind("<Return>", lambda e: send_message())

send_btn = AnimatedButton(controls, "Send  ➤", BLUE, send_message)
send_btn.pack(side=tk.LEFT, padx=(0, 8))
voice_btn = AnimatedButton(controls, "🎤 Voice", GREEN, start_voice_input)
voice_btn.pack(side=tk.LEFT)

# ---------- Chat area ----------
chat_frame = tk.Frame(root, bg=CARD, highlightthickness=1, highlightbackground="#e2e8f0")
chat_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)

scroll = tk.Scrollbar(chat_frame, relief=tk.FLAT)
scroll.pack(side=tk.RIGHT, fill=tk.Y)
chat = tk.Text(chat_frame, wrap=tk.WORD, font=(FONT, 11), bg=CARD, relief=tk.FLAT,
               padx=15, pady=15, state=tk.DISABLED, yscrollcommand=scroll.set)
chat.pack(fill=tk.BOTH, expand=True)
scroll.config(command=chat.yview)

chat.tag_config("user", background="#dbeafe", foreground="#1e3a8a", justify="left",
                lmargin1=10, lmargin2=10, rmargin=180, spacing1=6, spacing3=6)
chat.tag_config("bot", background="#e8eef6", foreground=DARK,
                lmargin1=10, lmargin2=10, rmargin=180, spacing1=6, spacing3=6)
chat.tag_config("gap", font=(FONT, 4))
chat.tag_config("you_label", foreground=BLUE, font=(FONT, 9, "bold"),
                lmargin1=10, spacing1=4, spacing3=2)
chat.tag_config("bot_label", foreground="#0d9488", font=(FONT, 9, "bold"),
                lmargin1=10, spacing1=4, spacing3=2)

clear_chat()
fade_in_window()

if __name__ == "__main__":
    root.mainloop()