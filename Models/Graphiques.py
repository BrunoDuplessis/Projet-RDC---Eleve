# -*- coding: utf-8 -*-
"""
Tracé de graphiques interactifs avec Plotly : zoom (rectangle à la souris,
double-clic pour revenir à la vue complète) et lecture des valeurs des
courbes au survol du pointeur.
"""
import os
import plotly.graph_objects as go
from plotly.colors import qualitative
from plotly.subplots import make_subplots


def figure(panneaux, nrows=1, ncols=1, x=None, xlabel=None, hauteur=None):
    """
    Construit une figure composée de nrows x ncols graphiques.

    panneaux : liste de dictionnaires (un par graphique, rangés ligne par ligne) :
        - courbes  : dictionnaire {nom de la courbe : vecteur des ordonnées}
        - x        : vecteur des abscisses (par défaut, celui passé à figure)
        - titre, xlabel, ylabel : textes (facultatifs, xlabel par défaut
                     celui passé à figure)
        - empile   : True pour des aires empilées (facultatif)
        - lier_x   : False pour ne pas synchroniser le zoom de ce graphique
                     avec les autres (facultatif, True par défaut)

    Une courbe de même nom garde la même couleur dans tous les graphiques et
    n'apparaît qu'une fois dans la légende (un clic la masque partout).
    """
    fig = make_subplots(rows=nrows, cols=ncols,
                        subplot_titles=[p.get('titre', '') for p in panneaux])
    couleurs = {}
    axe_ref = None
    for k, p in enumerate(panneaux):
        ligne, col = k // ncols + 1, k % ncols + 1
        for nom, y in p['courbes'].items():
            nouveau = nom not in couleurs
            if nouveau:
                couleurs[nom] = qualitative.Plotly[len(couleurs) % len(qualitative.Plotly)]
            fig.add_trace(go.Scatter(x=p.get('x', x), y=y, mode='lines', name=nom,
                                     legendgroup=nom, showlegend=nouveau,
                                     line=dict(color=couleurs[nom]),
                                     stackgroup='empile' if p.get('empile') else None,
                                     hovertemplate='%{y:.2f}'),
                          row=ligne, col=col)
        fig.update_xaxes(title_text=p.get('xlabel', xlabel), row=ligne, col=col)
        fig.update_yaxes(title_text=p.get('ylabel'), row=ligne, col=col)
        if p.get('lier_x', True):
            if axe_ref is None:
                axe_ref = 'x' if k == 0 else 'x%d' % (k + 1)
            else:
                fig.update_xaxes(matches=axe_ref, row=ligne, col=col)
    fig.update_layout(height=hauteur or 150 + 300 * nrows, hovermode='x unified',
                      legend=dict(orientation='h', yref='container', yanchor='bottom', y=0),
                      margin=dict(b=110))
    return fig


def enregistrer(fig, chemin, largeur=1200):
    """
    Enregistre la figure en HTML interactif (chemin + '.html') et en image
    PNG (chemin + '.png'). L'export PNG nécessite le paquet kaleido.
    """
    os.makedirs(os.path.dirname(chemin) or '.', exist_ok=True)
    fig.write_html(chemin + '.html')
    try:
        fig.write_image(chemin + '.png', width=largeur, height=fig.layout.height)
    except Exception as erreur:
        # kaleido (et le navigateur Chrome qu'il utilise) n'est pas toujours
        # disponible, notamment en ligne : on garde alors seulement le HTML.
        print("Export PNG impossible (%s) : seul le fichier HTML a été enregistré."
              % type(erreur).__name__)
