# Bolidex-photos

Les photos des cartes du [Bolidex](https://github.com/Isaac-coffe/Bolidex), un jeu de cartes de voitures à collectionner.

- `site/` : ce que Cloudflare met en ligne. Les photos sont dans `site/images/voitures/<série>/`, au même chemin que dans le jeu.
- `etat.json` et `scripts/synchroniser.py` : copie automatique, toutes les heures, des photos nouvelles ou remplacées dans Bolidex.
- Format : WebP qualité 75, 1 200 pixels de large au plus.
- Les photos viennent de sources sous licence libre. L'auteur est indiqué au dos de chaque carte, dans le jeu.
- Ne pas activer GitHub Pages ici : la mise en ligne passe par Cloudflare Pages.

Isaac Coffe et Claude
