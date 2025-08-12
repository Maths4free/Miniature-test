#!/usr/bin/env python3
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.offsetbox import TextArea, AnchoredOffsetbox, HPacker

# --- Partie centrale en LaTeX (équation inchangée) ---
mpl.rcParams['text.usetex'] = True
# Définition manuelle de \binom via \choose sans charger amsmath
# et définition de \erf comme opérateur non italique
mpl.rcParams['text.latex.preamble'] = (
    r'\usepackage[utf8]{inputenc}'
    r'\usepackage[T1]{fontenc}'
    r'\usepackage{xcolor}'
    # redéfinition de \binom pour utiliser la primitive TeX \choose
    r'\def\binom#1#2{{#1\choose#2}}'
    # définition de \erf comme opérateur non italique
    r'\def\erf{\mathop{\mathrm{erf}}}'
)

# Couleurs demandées
color_title      = (243/255, 186/255,  68/255)   # RGB{243,186,68}
color_int        = (243/255, 186/255,  68/255)   # même que title pour les ∫
color_sum        = (173/255, 216/255, 230/255)   # RGB{173,216,230} pour les ∑
color_bottom_txt = (243/255, 186/255,  68/255)   # RGB{243,186,68}

# Création de la figure avec fond noir (taille et dpi modifiés pour 1280×720 px)
fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor='black')
ax = fig.add_axes([0, 0, 1, 1])
ax.axis('off')
ax.set_facecolor('black')

# Équation centrale en blanc, cadre en blanc
fig.text(
    0.5, 0.557,
    r"$\displaystyle \int_0^{\frac{\sqrt{2}}{2}} \erf\left(\frac{1}{\sqrt{1-x^2}}\right)\,\mathrm{d}x$",
    ha='center', va='center', fontsize=73.5,
    color='white',
    bbox=dict(boxstyle="round,pad=0.5", edgecolor="white", facecolor="none", linewidth=2.5)
)

# --- Partie en rendu natif pour le texte du haut et le bas ---
# Désactivation de usetex pour ces éléments
mpl.rcParams['text.usetex'] = False

# Texte du haut en couleur title
top_text = TextArea(
    "ÉPISODE 04 : UNE BELLE INTÉGRALE",
    textprops=dict(
        color=color_title,
        fontsize=53,
        fontweight="bold",
        fontname="Times New Roman"
    )
)
top_box = AnchoredOffsetbox(
    loc=9,
    child=top_text,
    pad=0.,
    frameon=False,
    bbox_to_anchor=(0.5, 0.9),
    bbox_transform=fig.transFigure,
    borderpad=0.
)
fig.add_artist(top_box)

# Équation du bas, ∫ en color_int, ∑ en color_sum, = en blanc
ta1 = TextArea(r"$\iint_{\mathrm{D}}$", textprops=dict(color=color_int, fontsize=43))
ta2 = TextArea("=", textprops=dict(color="white", fontsize=43))
ta3 = TextArea(r"$\iint_{\Delta}\, \ \ $", textprops=dict(color=color_sum, fontsize=43))
ta4 = TextArea(r"$\longrightarrow $", textprops=dict(color="white", fontsize=43))
ta5 = TextArea(r"$\,\ \ , \frac{d}{dx}$".replace(", ", ""), textprops=dict(color=color_int, fontsize=43))
ta6 = TextArea(r"$\int $", textprops=dict(color=color_sum, fontsize=43))
ta7 = TextArea("=", textprops=dict(color="white", fontsize=43))
ta8 = TextArea(r"$\int$", textprops=dict(color=color_sum, fontsize=43))
ta9 = TextArea(r"$\frac{\partial }{\partial  x}$", textprops=dict(color=color_int, fontsize=43))

hp = HPacker(children=[ta1, ta2, ta3, ta4, ta5, ta6, ta7, ta8, ta9], align="center", pad=0, sep=10)
bot_box = AnchoredOffsetbox(loc=8, child=hp, pad=0., frameon=False,
                            bbox_to_anchor=(0.5, 0.185),
                            bbox_transform=fig.transFigure, borderpad=0.)
fig.add_artist(bot_box)

# Texte du bas sur une seule ligne
fig.text(
    0.5,
    0.13,
    "(Changement de variable et méthode de Feymann)",
    ha='center', va='center',
    fontsize=48.5,
    fontname="Times New Roman",
    color=color_bottom_txt
)

# Sauvegarde de l'image en PNG (format et dpi modifiés pour YouTube)
plt.savefig("thumbnail.png", dpi=100, bbox_inches='tight')
plt.show()
