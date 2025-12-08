

dark_theme = {
    "BG_MAIN": "#1e1e1e",
    "BG_FRAME": "#252525",
    "BG_LIST": "#e8e6e1",
    "FG_TEXT": "#2d2d2d",
    "FG_DONE": "#7c7c7c",
    "BTN_BG": "#3a3a3a",
    "BTN_HOVER": "#4a4a4a",
    "BTN_FG": "#f0f0f0",
    "SELECT_BG": "#b8b5ae",
    "SELECT_FG": "#1e1e1e"
}

light_theme = {
    "BG_MAIN": "#f2f2f2",
    "BG_FRAME": "#ffffff",
    "BG_LIST": "#f9f9f9",
    "FG_TEXT": "#222222",
    "FG_DONE": "#8e8e8e",
    "BTN_BG": "#dddddd",
    "BTN_HOVER": "#cfcfcf",
    "BTN_FG": "#222222",
    "SELECT_BG": "#c9d1ff",
    "SELECT_FG": "#000000"
}


def apply_theme(root, frame, entry, listbox, buttons, theme):
    """Tüm widget'lara temayı uygular."""

    # Temayı oku
    BG_MAIN = theme["BG_MAIN"]
    BG_FRAME = theme["BG_FRAME"]
    BG_LIST = theme["BG_LIST"]
    FG_TEXT = theme["FG_TEXT"]
    FG_DONE = theme["FG_DONE"]
    BTN_BG = theme["BTN_BG"]
    BTN_HOVER = theme["BTN_HOVER"]
    BTN_FG = theme["BTN_FG"]
    SELECT_BG = theme["SELECT_BG"]
    SELECT_FG = theme["SELECT_FG"]

    # Root
    root.configure(fg_color=BG_MAIN)

    # Frame
    frame.configure(fg_color=BG_FRAME)

    # Entry
    entry.configure(
        fg_color=BG_LIST,
        text_color=FG_TEXT
    )

    # Listbox
    listbox.configure(
        bg=BG_LIST,
        fg=FG_TEXT,
        selectbackground=SELECT_BG,
        selectforeground=SELECT_FG
    )

    # Butonlara uygula
    for btn in buttons:
        btn.configure(
            fg_color=BTN_BG,
            hover_color=BTN_HOVER,
            text_color=BTN_FG
        )

    return theme
