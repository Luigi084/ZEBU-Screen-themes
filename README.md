# Themes for ZEBU Screen

[Français](README.fr.md)

The theme catalogue of [ZEBU Screen](https://github.com/Luigi084/ZEBU-Screen), the touch interface for Klipper.

![The catalogue on the screen](docs/catalogue-en.png)

## Install a theme

On the screen: **Settings > Theme > More themes**, then touch the one you like. Needs ZEBU Screen 1.9.0 or later.

## Add yours

1. Create `themes/<your-theme>/theme.json` (lowercase, digits and hyphens in the folder name):

```json
{
  "name": "My theme",
  "author": "Your name",
  "version": 1,
  "bg": "#101012",
  "text": "#f5f3f2",
  "accent": "#e0252d"
}
```

2. Add the other colours if you like: [list of keys](https://github.com/Luigi084/ZEBU-Screen/blob/main/docs/THEMES.md). `order`, `font` and `font_display` are not accepted here.
3. A background picture? Put `background.jpg` or `background.png` in the folder and add `"background_image": "background.jpg"`. 1 MB at most, sides from 480 to 1920 pixels.
   A pattern drawn by the screen itself (ZEBU Screen 1.11 and later): `"pattern"` (`gradient`, `honeycomb`, `treadplate`, `carbon3d`), with `"pattern_relief"` (0 to 100) and `"pattern_scale"` (50 to 200). It also needs the same pattern as `background.jpg`, shown by older versions: [ZEBU Theme Studio](https://github.com/Luigi084/ZEBU-Theme-Studio) makes both.
4. Open a pull request. The check is automatic and tells you what to fix.

To change a published theme, raise `version` by 1: screens will offer the update. Leave `index.json` alone, it is built automatically.

To check at home:

```
git clone --depth 1 https://github.com/Luigi084/ZEBU-Screen.git .zebu
pip install pillow
python3 tools/themes.py check
```

## What is refused

- Text with too little contrast to be read one metre from the machine.
- Pictures, logos or characters you have no rights to.

## License

Themes are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), credited to the author named in each `theme.json`. By adding a theme you accept this license. The tools in `tools/` are GPL-3.0, like ZEBU Screen.

## Author

Catalogue created by [Luigi Laplace](https://github.com/Luigi084). Each theme belongs to its author.
