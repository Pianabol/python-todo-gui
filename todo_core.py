# todo_core.py

DOSYA_ADI = "gorevler.txt"

def gorevleri_yukle():
    gorevler = []
    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as f:
            for satir in f:
                s = satir.strip()
                if s:
                    gorevler.append(s)
    except FileNotFoundError:
        with open(DOSYA_ADI, "w", encoding="utf-8"):
            pass
    return gorevler

def gorevleri_kaydet(gorevler):
    with open(DOSYA_ADI, "w", encoding="utf-8") as f:
        for g in gorevler:
            f.write(g + "\n")

def _ayristir(g):
    if g.startswith("[x] "):
        return True, g[4:]
    if g.startswith("[ ] "):
        return False, g[4:]
    return False, g

def _birlestir(done, text):
    return ("[x] " if done else "[ ] ") + text

def normalize_gorevler(gorevler):
    return [_birlestir(*_ayristir(g)) for g in gorevler]

def gorev_ekle(gorevler, gorev_metin):
    gorev_metin = gorev_metin.strip()
    if gorev_metin:
        gorevler.append(_birlestir(False, gorev_metin))

def gorev_duzenle(gorevler, index, yeni_metin):
    yeni_metin = yeni_metin.strip()
    if 0 <= index < len(gorevler) and yeni_metin:
        done, _ = _ayristir(gorevler[index])
        gorevler[index] = _birlestir(done, yeni_metin)

def gorev_tamamla_toggle(gorevler, index):
    done, text = _ayristir(gorevler[index])
    gorevler[index] = _birlestir(not done, text)

def gorev_sil(gorevler, index):
    del gorevler[index]
