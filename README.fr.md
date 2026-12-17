# Thèmes pour ZEBU Screen

[English](README.md)

Le catalogue de thèmes de [ZEBU Screen](https://github.com/Luigi084/ZEBU-Screen), l'interface tactile pour Klipper.

![Le catalogue sur l'écran](docs/catalogue-fr.png)

## Installer un thème

Sur l'écran : **Réglages > Thème > Plus de thèmes**, puis touchez celui qui vous plaît. Il faut ZEBU Screen 1.9.0 ou plus récent.

## Proposer le vôtre

1. Créez `themes/<votre-theme>/theme.json` (minuscules, chiffres et tirets dans le nom du dossier) :

```json
{
  "name": "Mon thème",
  "author": "Votre nom",
  "version": 1,
  "bg": "#101012",
  "text": "#f5f3f2",
  "accent": "#e0252d"
}
```

2. Ajoutez les autres couleurs si vous voulez : [liste des clés](https://github.com/Luigi084/ZEBU-Screen/blob/main/docs/THEMES.fr.md). `order`, `font` et `font_display` ne sont pas acceptés ici.
3. Une image de fond ? Mettez `background.jpg` ou `background.png` dans le dossier, et ajoutez `"background_image": "background.jpg"`. 1 Mo maximum, côtés de 480 à 1920 pixels.
   Un motif dessiné par l'écran lui-même (ZEBU Screen 1.11 et plus) : `"pattern"` (`gradient`, `honeycomb`, `treadplate`, `carbon3d`), avec `"pattern_relief"` (0 à 100) et `"pattern_scale"` (50 à 200). Il faut aussi le même motif en `background.jpg`, affiché par les versions plus anciennes : [ZEBU Theme Studio](https://github.com/Luigi084/ZEBU-Theme-Studio) fabrique les deux.
4. Ouvrez une pull request. Le contrôle est automatique et dit quoi corriger.

Pour modifier un thème publié, augmentez `version` de 1 : les écrans proposeront la mise à jour. Ne touchez pas à `index.json`, il est fabriqué tout seul.

Pour contrôler chez vous :

```
git clone --depth 1 https://github.com/Luigi084/ZEBU-Screen.git .zebu
pip install pillow
python3 tools/themes.py check
```

## Ce qui est refusé

- Un texte trop peu contrasté pour être lu à un mètre de la machine.
- Une image, un logo ou un personnage dont vous n'avez pas les droits.

## Licence

Les thèmes sont sous [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr), au nom de l'auteur indiqué dans chaque `theme.json`. En proposant un thème, vous acceptez cette licence. Les outils de `tools/` sont sous GPL-3.0, comme ZEBU Screen.

## Auteur

Catalogue créé par [Luigi Laplace](https://github.com/Luigi084). Chaque thème reste à son auteur.
