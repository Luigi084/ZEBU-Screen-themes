#!/usr/bin/env python3
"""Contrôle les thèmes et fabrique index.json, le catalogue lu par ZEBU Screen.

    python3 tools/themes.py check     # contrôle tout, n'écrit rien
    python3 tools/themes.py index     # contrôle, puis écrit index.json

Les couleurs sont jugées par ZEBU Screen lui-même : son dépôt doit être dans .zebu/, à côté de
ce dépôt, ou indiqué par la variable ZEBU_SCREEN. Il faut aussi Pillow pour les images.
"""
import base64
import hashlib
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZEBU = next((p for p in (os.environ.get("ZEBU_SCREEN", ""), f"{ROOT}/.zebu", f"{ROOT}/../ZEBU-Screen", f"{ROOT}/../zebu-screen")
             if p and os.path.isfile(f"{p}/zscreen/theme.py")), "")
if not ZEBU:
    sys.exit("ZEBU Screen introuvable :  git clone --depth 1 https://github.com/Luigi084/ZEBU-Screen.git .zebu")
sys.path.insert(0, ZEBU)
from zscreen.theme import complete, contrast                     # noqa: E402

FORMAT = 1
ID = re.compile(r"[a-z0-9][a-z0-9-]{1,39}")
IMAGES = ("background.png", "background.jpg")
MAX_IMAGE, MAX_SIDE, MIN_SIDE = 1024 * 1024, 1920, 480
KEYS = {"name", "author", "version", "bg", "surface", "raised", "line", "text", "muted", "accent", "onAccent", "hot", "ok", "warn", "err",
        "radius", "relief", "background", "background_image", "pattern", "pattern_relief", "pattern_scale"}


def image_info(path, theme):
    """Renvoie (catalogue, vignette, erreurs) pour une image de fond."""
    from PIL import Image
    errors = []
    with open(path, "rb") as f:
        data = f.read()
    try:
        im = Image.open(io.BytesIO(data))
        im.load()
    except Exception as e:
        return None, "", [f"image illisible ({e})"]
    if len(data) > MAX_IMAGE:
        errors.append(f"image de {len(data) // 1024} Ko, maximum {MAX_IMAGE // 1024} Ko")
    if im.format != ("PNG" if path.endswith(".png") else "JPEG"):
        errors.append(f"l'image est au format {im.format}, pas celui de son nom")
    if max(im.size) > MAX_SIDE or min(im.size) < MIN_SIDE:
        errors.append(f"image de {im.width}x{im.height} : côtés entre {MIN_SIDE} et {MAX_SIDE} pixels")
    im = im.convert("RGB")
    b = im.resize((64, 64)).tobytes()
    pixels = ["#" + b[i:i + 3].hex() for i in range(0, len(b), 3)]
    for key, mini in (("text", 4.5), ("muted", 3)):     # lisible même sur les zones les moins favorables
        c = sorted(contrast(theme[key], px) for px in pixels)[len(pixels) // 20]
        if c < mini:
            errors.append(f"« {key} » se lit mal sur l'image : contraste {c:.1f}, il faut au moins {mini}")
    im.thumbnail((320, 320))
    b = io.BytesIO()
    im.save(b, "JPEG", quality=60, optimize=True)
    return ({"file": os.path.basename(path), "sha256": hashlib.sha256(data).hexdigest(), "size": len(data)},
            "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode(), errors)


def inspect(folder, tid):
    """Renvoie (ligne du catalogue, erreurs)."""
    if not ID.fullmatch(tid):
        return None, ["nom de dossier : minuscules sans accent, chiffres et tirets, 2 à 40 caractères"]
    if os.path.exists(f"{ZEBU}/themes/{tid}.json"):
        return None, ["ce nom de dossier est celui d'un thème fourni avec ZEBU Screen"]
    files = set(os.listdir(folder))
    errors = [f"fichier en trop : {f}" for f in sorted(files - {"theme.json", *IMAGES})]
    imgs = [f for f in IMAGES if f in files]
    if len(imgs) > 1:
        errors.append("une seule image : background.png ou background.jpg")
    try:
        with open(f"{folder}/theme.json", encoding="utf-8") as f:
            raw = json.load(f)
    except (OSError, ValueError) as e:
        return None, errors + [f"theme.json illisible ({e})"]
    if not isinstance(raw, dict):
        return None, errors + ["theme.json doit contenir un objet { … }"]
    errors += [f"« {k} » n'est pas accepté ici" for k in raw if k not in KEYS]
    name, author, version = raw.get("name"), raw.get("author"), raw.get("version")
    if not (isinstance(name, str) and 2 <= len(name.strip()) <= 24):
        errors.append("« name » : 2 à 24 caractères")
    if not (isinstance(author, str) and 2 <= len(author.strip()) <= 30):
        errors.append("« author » : 2 à 30 caractères")
    if type(version) is not int or version < 1:
        errors.append("« version » : un nombre entier, 1 pour commencer")
    if raw.get("background_image", "") != (imgs[0] if imgs else ""):
        errors.append("« background_image » doit donner le nom de l'image du dossier, et rien s'il n'y en a pas")
    if raw.get("pattern") and not imgs:
        # motif dessiné par ZEBU Screen 1.11 et plus ; les versions plus anciennes affichent l'image à sa place
        errors.append("« pattern » demande aussi l'image du même motif (background.jpg), pour les versions plus anciennes")
    t, bad, warns = complete({k: v for k, v in raw.items() if k != "background_image"}, tid)
    errors += bad + warns                               # ici, un contraste insuffisant est un refus
    image, thumb = None, ""
    if imgs and not bad:
        image, thumb, more = image_info(f"{folder}/{imgs[0]}", t)
        errors += more
    look = {k: v for k, v in raw.items() if k not in ("author", "version", "background_image")}
    return {"id": tid, "author": author, "version": version, "theme": look, "image": image, "thumb": thumb}, errors


def main():
    if sys.argv[1:] not in (["check"], ["index"]):
        sys.exit(__doc__)
    path = f"{ROOT}/index.json"
    old = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            old = {e["id"]: e for e in json.load(f)["themes"]}
    rows, names, bad = [], {}, 0
    for tid in sorted(os.listdir(f"{ROOT}/themes")):
        if not os.path.isdir(f"{ROOT}/themes/{tid}"):
            continue
        row, errors = inspect(f"{ROOT}/themes/{tid}", tid)
        if row and not errors:
            key = row["theme"]["name"].strip().lower()
            if key in names:
                errors.append(f"même « name » que {names[key]}")
            names[key] = tid
            was = old.get(tid)
            if was and (was["theme"], was["image"]) != (row["theme"], row["image"]) and row["version"] <= was["version"]:
                errors.append(f"le thème a changé : passer « version » à {was['version'] + 1}")
        print(("refusé  " if errors else "correct ") + tid)
        for e in errors:
            print("        -", e)
        bad += bool(errors)
        rows.append(row)
    if bad:
        sys.exit(f"{bad} thème(s) à corriger.")
    if sys.argv[1] == "index":
        rows.sort(key=lambda r: r["theme"]["name"].lower())
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump({"format": FORMAT, "themes": rows}, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print(f"index.json : {len(rows)} thème(s)")


if __name__ == "__main__":
    main()
