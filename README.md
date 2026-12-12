# 3mber Nyx

Thème braise pour [T3 Code](https://t3.codes). Le fond est un ciel de braises — des charbons incandescents dessinés en points LED minuscules, avec une grille LED, des reflets de chaleur orange et ambre derrière des panneaux translucides, comme le look par défaut de T3.

![Nouveau thread](previews/hero.png)
![Espace vide](previews/main.png)

## Ember-Nyx et 3mber Nyx Plus

Ce repo contient deux thèmes. Tu peux installer l'un, l'autre ou les deux, et basculer entre eux dans le sélecteur de thème de T3.

- **Ember-Nyx** ne change que les couleurs et le fond.
- **3mber Nyx Plus** utilise le même ciel de braises et ajoute deux changements de mise en page.
  - **Sidebar rows, titre d'abord.** Chaque ligne affiche le titre du thread en premier, puis le projet et le statut, puis les autres détails (ordinateur, branche…). Les marqueurs pin et brouillon passent avant le titre.
  - **Model picker compact.** La recherche est en haut, suivie des icônes de providers, de la liste des modèles et des touches effort en verre coulissant. Les touches effort se cachent pour les modèles qui ne les utilisent pas. « Fast » est une seule touche on/off, et les étoiles favori luisent braise. Le bouton d'ajout de provider est au bout de la rangée de providers.

## Install

Télécharge le fichier du thème et applique-le avec la CLI `t3`.

Installer Ember-Nyx :

```sh
curl -fsSL https://raw.githubusercontent.com/valthvn/3mber-nyx-theme/main/ember-nyx.json -o ember-nyx.json
t3 theme set ember-nyx.json
```

Installer 3mber Nyx Plus :

```sh
curl -fsSL https://raw.githubusercontent.com/valthvn/3mber-nyx-theme/main/3mber-nyx-plus.json -o 3mber-nyx-plus.json
t3 theme set 3mber-nyx-plus.json
```

T3 applique le thème immédiatement dans l'app desktop et dans le navigateur. Si tu installes les deux, le dernier appliqué devient actif. Pour revenir au thème par défaut, choisis un autre thème dans le sélecteur ou lance `t3 theme set t3-chat`.

### Installer avec une IA

Colle ceci dans un thread T3 Code (ou donne-le à n'importe quel agent avec accès shell) :

> Installe le thème 3mber Nyx Plus depuis https://github.com/valthvn/3mber-nyx-theme. Suis la section « Instructions for agents » de son README.

Ton agent te demandera si tu veux Ember-Nyx, 3mber Nyx Plus, ou les deux. Nomme ton choix dans le message pour passer la question (« installe 3mber Nyx Plus », « Ember-Nyx pur », « les deux »).

### Instructions for agents

1. Ce repo contient deux thèmes. **Ember-Nyx** ne change que les couleurs et le fond. **3mber Nyx Plus** garde le même ciel de braises et ajoute les sidebar rows titre-d'abord et le model picker compact. Les deux peuvent être installés côte à côte.
2. Sauf si l'utilisateur a déjà dit « 3mber Nyx Plus », « Ember-Nyx pur » ou « les deux », demande lequel il veut. Dire « le thème 3mber-nyx » seul n'est pas un choix, donc demande. S'il veut les deux, demande lequel rendre actif maintenant.
3. Télécharge chaque fichier choisi depuis `https://raw.githubusercontent.com/valthvn/3mber-nyx-theme/main/ember-nyx.json` et `https://raw.githubusercontent.com/valthvn/3mber-nyx-theme/main/3mber-nyx-plus.json`.
4. Si la commande `t3` est disponible, lance `t3 theme set <path>` pour chaque fichier. Sinon appelle l'outil `t3_theme_set` avec `themeId` à `"ember-nyx"` ou `"3mber-nyx-plus"` et le JSON du fichier dans `theme`.
5. Chaque installation bascule T3 sur ce thème : installe en dernier celui que l'utilisateur veut actif. Ne supprime pas les autres thèmes déjà installés.
6. N'édite pas les fichiers JSON. Ils sont proches de la limite de taille CSS des thèmes T3.

## Prérequis

- T3 Code Nightly (décembre 2026 ou plus récent).
- App desktop ou navigateur. L'app mobile n'utilise pas les thèmes.

## Notes

- 3mber Nyx est sombre uniquement. Il reste sombre même si ton système est en mode clair.
- La translucidité des panneaux suit le slider **Glass opacity** dans **Settings > Appearance**. Autour de 40 % donne le meilleur rendu et correspond aux captures.
- Le fond braise s'adapte à toutes les tailles de fenêtre.
- Si une future mise à jour de T3 change sa mise en page, les éléments touchés retombent sur le look par défaut de T3 sans casser l'app.

## Builder toi-même

`theme.css` contient les styles partagés, `plus.css` ajoute la mise en page 3mber Nyx Plus, `art.py` génère le ciel de braises, et `build.py` assemble le tout en `ember-nyx.json` et `3mber-nyx-plus.json`.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build.py
```

La variante Plus utilise un artwork plus petit (400×225, comme `nyx-plus`) pour rester sous la limite de 20 000 caractères de CSS des thèmes T3.

## Crédits

Inspiré du thème [Nyx](https://github.com/Deepusleepy/t3-nyx-theme) de Deepusleepy (MIT) — mêmes techniques (ciel généré, grille LED, verre translucide, reflets), repeintes en braises : charbons bruns, chaleur orange et ambre, étincelles au lieu d'étoiles. Merci à lui !

## Licence

[MIT](LICENSE)
