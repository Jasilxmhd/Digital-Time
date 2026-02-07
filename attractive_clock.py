import customtkinter as ctk
from datetime import datetime

# ----------------------------
# App setup
# ----------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Neon Clock")
app.geometry("520x320")
app.resizable(False, False)

# Center window (optional)
app.update_idletasks()
w, h = 520, 320
x = (app.winfo_screenwidth() // 2) - (w // 2)
y = (app.winfo_screenheight() // 2) - (h // 2)
app.geometry(f"{w}x{h}+{x}+{y}")

# ----------------------------
# Styles
# ----------------------------
BG_DARK = "#0b1220"
BG_LIGHT = "#f3f5f7"
CARD_DARK = "#0f1b2e"
CARD_LIGHT = "#ffffff"

ACCENT = "#23d5ff"   # neon cyan
ACCENT2 = "#a855f7"  # neon purple

app.configure(fg_color=BG_DARK)

# ----------------------------
# Top bar (title + theme toggle)
# ----------------------------
top = ctk.CTkFrame(app, fg_color="transparent")
top.pack(fill="x", padx=18, pady=(14, 8))

title = ctk.CTkLabel(
    top,
    text="Neon Clock",
    font=("Segoe UI", 18, "bold"),
    text_color=ACCENT
)
title.pack(side="left")

def toggle_theme():
    mode = ctk.get_appearance_mode()
    if mode == "Dark":
        ctk.set_appearance_mode("light")
        app.configure(fg_color=BG_LIGHT)
        card.configure(fg_color=CARD_LIGHT, border_color="#e5e7eb")
        hint.configure(text_color="#334155")
        date_label.configure(text_color="#334155")
        time_shadow.configure(text_color="#cbd5e1")
        theme_btn.configure(text="🌙 Dark")
    else:
        ctk.set_appearance_mode("dark")
        app.configure(fg_color=BG_DARK)
        card.configure(fg_color=CARD_DARK, border_color="#20314d")
        hint.configure(text_color="#cbd5e1")
        date_label.configure(text_color="#cbd5e1")
        time_shadow.configure(text_color="#0a0f1a")
        theme_btn.configure(text="☀️ Light")

theme_btn = ctk.CTkButton(
    top,
    text="☀️ Light",
    width=110,
    corner_radius=14,
    fg_color="#111827",
    hover_color="#0b1020",
    command=toggle_theme
)
theme_btn.pack(side="right")

# ----------------------------
# Card (glass look)
# ----------------------------
card = ctk.CTkFrame(
    app,
    fg_color=CARD_DARK,
    corner_radius=26,
    border_width=1,
    border_color="#20314d"
)
card.pack(fill="both", expand=True, padx=18, pady=12)

# Small hint
hint = ctk.CTkLabel(
    card,
    text="Your local time",
    font=("Segoe UI", 14),
    text_color="#cbd5e1"
)
hint.pack(pady=(22, 0))

# Time container (for shadow + glow effect)
time_wrap = ctk.CTkFrame(card, fg_color="transparent")
time_wrap.pack(pady=(12, 0))

# Shadow (slightly below, darker)
time_shadow = ctk.CTkLabel(
    time_wrap,
    text="",
    font=("Consolas", 64, "bold"),
    text_color="#0a0f1a"
)
time_shadow.place(x=4, y=4)

# Main time (neon)
time_label = ctk.CTkLabel(
    time_wrap,
    text="",
    font=("Consolas", 64, "bold"),
    text_color=ACCENT
)
time_label.pack()

# Date + day
date_label = ctk.CTkLabel(
    card,
    text="",
    font=("Segoe UI", 16, "bold"),
    text_color="#cbd5e1"
)
date_label.pack(pady=(14, 0))

# Bottom neon line (decor)
neon_line = ctk.CTkProgressBar(card, height=10, corner_radius=10)
neon_line.pack(fill="x", padx=34, pady=(24, 22))
neon_line.set(0.7)
neon_line.configure(progress_color=ACCENT2)

# ----------------------------
# Clock update logic (blinking colon)
# ----------------------------
blink = True

def update_clock():
    global blink
    now = datetime.now()

    # blinking ":" effect
    sep = ":" if blink else " "
    blink = not blink

    t = now.strftime(f"%H{sep}%M{sep}%S")
    d = now.strftime("%A • %d %B %Y")

    time_label.configure(text=t)
    time_shadow.configure(text=t)
    date_label.configure(text=d)

    app.after(1000, update_clock)

update_clock()
app.mainloop()
