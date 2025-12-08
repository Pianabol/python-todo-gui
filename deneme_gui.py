from todo_core import (
    gorevleri_yukle, gorevleri_kaydet, gorev_ekle,
    gorev_sil, gorev_duzenle, gorev_tamamla_toggle,
    normalize_gorevler, _ayristir
)

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox

# Tema yönetimi
from theme_manager import dark_theme, light_theme, apply_theme

# Başlangıç teması
current_theme = "dark"
theme = dark_theme

# Görevleri yükle
gorevler = normalize_gorevler(gorevleri_yukle())

# CustomTkinter ayarları
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


# --------------------------------------------------
# GÖREV LİSTELEME
# --------------------------------------------------
def guncelle_liste():
    listbox.delete(0, "end")
    for g in gorevler:
        listbox.insert("end", g)

    for i, g in enumerate(gorevler):
        done, _ = _ayristir(g)
        renk = theme["FG_DONE"] if done else theme["FG_TEXT"]
        listbox.itemconfig(i, fg=renk)


# --------------------------------------------------
# CRUD FONKSİYONLARI
# --------------------------------------------------
def gui_gorev_ekle(event=None):
    g = entry.get().strip()
    if not g:
        messagebox.showwarning("Uyarı", "Görev boş olamaz.")
        return

    gorev_ekle(gorevler, g)
    gorevleri_kaydet(gorevler)
    guncelle_liste()
    entry.delete(0, "end")


def gui_gorev_sil():
    secili = listbox.curselection()
    if not secili:
        messagebox.showwarning("Uyarı", "Silinecek görevi seçin.")
        return

    gorev_sil(gorevler, secili[0])
    gorevleri_kaydet(gorevler)
    guncelle_liste()


def gui_gorev_duzenle():
    secili = listbox.curselection()
    if not secili:
        messagebox.showwarning("Uyarı", "Düzenlenecek görevi seçin.")
        return

    index = secili[0]
    done, eski_metin = _ayristir(gorevler[index])

    # Yeni popup pencere
    popup = ctk.CTkToplevel(root)
    popup.title("Görevi Düzenle")
    popup.geometry("350x180")
    popup.resizable(False, False)

    # Arka plan tema ile uyumlu olsun
    popup.configure(fg_color=theme["BG_MAIN"])

    # Frame
    frm = ctk.CTkFrame(popup, fg_color=theme["BG_FRAME"], corner_radius=10)
    frm.pack(padx=20, pady=20, fill="both", expand=True)

    # Entry
    entry_edit = ctk.CTkEntry(
        frm,
        width=250,
        height=40,
        corner_radius=10,
        fg_color=theme["BG_LIST"],
        text_color=theme["FG_TEXT"]
    )
    entry_edit.pack(pady=10)
    entry_edit.insert(0, eski_metin)

    # Kaydet
    def kaydet():
        yeni = entry_edit.get().strip()
        if not yeni:
            messagebox.showwarning("Uyarı", "Metin boş olamaz.")
            return
        gorev_duzenle(gorevler, index, yeni)
        gorevleri_kaydet(gorevler)
        guncelle_liste()
        popup.destroy()

    btn_kaydet = ctk.CTkButton(
        frm,
        text="Kaydet",
        corner_radius=10,
        fg_color=theme["BTN_BG"],
        hover_color=theme["BTN_HOVER"],
        text_color=theme["BTN_FG"],
        command=kaydet
    )
    btn_kaydet.pack(pady=5)

    # İptal
    btn_iptal = ctk.CTkButton(
        frm,
        text="İptal",
        corner_radius=10,
        fg_color=theme["BTN_BG"],
        hover_color=theme["BTN_HOVER"],
        text_color=theme["BTN_FG"],
        command=popup.destroy
    )
    btn_iptal.pack()



def gui_tamamla():
    secili = listbox.curselection()
    if not secili:
        messagebox.showwarning("Uyarı", "Görev seçin.")
        return

    gorev_tamamla_toggle(gorevler, secili[0])
    gorevleri_kaydet(gorevler)
    guncelle_liste()


def gui_listbox_select(event):
    sc = listbox.curselection()
    if sc:
        done, text = _ayristir(gorevler[sc[0]])
        entry.delete(0, "end")
        entry.insert(0, text)


# --------------------------------------------------
# GUI TASARIMI
# --------------------------------------------------
root = ctk.CTk()
root.title("To-Do List - Themed Edition")

# FRAME
frame = ctk.CTkFrame(root, corner_radius=15)
frame.pack(padx=40, pady=40, fill="both", expand=True)

# ENTRY
entry = ctk.CTkEntry(frame, width=300, height=40, corner_radius=10)
entry.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
entry.bind("<Return>", gui_gorev_ekle)

# EKLE BUTTON
btn_ekle = ctk.CTkButton(frame, text="Ekle", width=100, height=40, corner_radius=15,
                         command=gui_gorev_ekle)
btn_ekle.grid(row=0, column=1, padx=10, pady=10)

# LISTBOX
listbox = tk.Listbox(
    frame, width=50, height=10,
    font=("Helvetica", 12),
    borderwidth=0,
    highlightthickness=0,
    relief="flat"
)
listbox.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")
listbox.bind("<<ListboxSelect>>", gui_listbox_select)

frame.grid_columnconfigure(0, weight=1)
frame.grid_rowconfigure(1, weight=1)

# BUTTONS
btn_duzenle = ctk.CTkButton(frame, text="Düzenle", height=40, corner_radius=15,
                            command=gui_gorev_duzenle)
btn_tamamla = ctk.CTkButton(frame, text="Tamamla", height=40, corner_radius=15,
                            command=gui_tamamla)
btn_sil = ctk.CTkButton(frame, text="Sil", height=40, corner_radius=15,
                        command=gui_gorev_sil)

btn_duzenle.grid(row=2, column=0, padx=10, pady=5, sticky="ew")
btn_tamamla.grid(row=2, column=1, padx=10, pady=5, sticky="ew")
btn_sil.grid(row=3, column=0, columnspan=2, padx=10, pady=10, sticky="ew")


# --------------------------------------------------
# TEMA UYGULAMA
# --------------------------------------------------
buttons = [btn_ekle, btn_duzenle, btn_tamamla, btn_sil]

apply_theme(root, frame, entry, listbox, buttons, theme)


# --------------------------------------------------
# TEMA DEĞİŞTİR BUTONU
# --------------------------------------------------
def switch_theme():
    global current_theme, theme

    if current_theme == "dark":
        current_theme = "light"
        theme = light_theme
    else:
        current_theme = "dark"
        theme = dark_theme

    apply_theme(root, frame, entry, listbox, buttons, theme)
    guncelle_liste()


btn_theme = ctk.CTkButton(
    root,
    text="Tema (Dark / Light)",
    height=40,
    corner_radius=15,
    fg_color="#555555",
    hover_color="#666666",
    command=switch_theme
)
btn_theme.pack(pady=10)


# --------------------------------------------------
# UYGULAMA BAŞLAT
# --------------------------------------------------
guncelle_liste()
root.mainloop()
