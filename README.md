# Apps Fréquence

Chaque app Fréquence en vraie application Android : plein écran, son propre logo, installable à côté des autres.

## Fabriquer les APK

1. Crée un dépôt **privé** sur GitHub (par exemple `frequence-apps`).
2. Envoie-y tout ce dossier, y compris le dossier caché `.github` :
   ```
   git init && git add . && git commit -m "Apps Fréquence"
   git branch -M main
   git remote add origin https://github.com/<toi>/frequence-apps.git
   git push -u origin main
   ```
3. Onglet **Actions** : la compilation démarre toute seule (environ 3 minutes).
4. Une fois finie, l'APK est dans **Releases** → « APK à installer ».

## Installer sur le téléphone

1. Sur le téléphone, ouvre la page **Releases** du dépôt (connecté à GitHub) et télécharge l'APK voulue :
   `Frequence-matin.apk`, `Frequence-job.apk`, `Frequence-revision.apk`, `Frequence-trail.apk`, `Frequence-nid.apk` (NID : recherche d'appartement à Nice), `Frequence-f42.apk` (Fréquence 42 : planning 42 jusqu'au diplôme) ou `Frequence-f2027.apk` (Fréquence 2027 : présidentielle, faits sourcés et programmes), `Atelier-IT.apk` (Atelier IT : fiches techniques d'installation, pas à pas),
   `Aurum.apk` (Aurum : budget, abonnements et achats), `Ogre-stellaire.apk` (Ogre stellaire : le jeu),
   et pour les apps de langages : `Coda-rouille.apk` (Rust), `Coda-bitabit.apk` (C++), `Coda-dodiese.apk` (C#) `Coda-miseenprod.apk` (Mise en prod : terminal, Git, SQL, API, sécurité, IA),
   `Coda-charpente.apk` (Charpente : architecture, conception, system design) `Coda-socle.apk` (Socle : algorithmes, structures de données, mémoire, réseau, bases) ou `Coda-mue.apk` (Mue : recoder en Python sans IA, classes, pandas, matplotlib).
2. Ouvre le fichier. Android demande d'autoriser Chrome à installer des applis : accepte.
3. Ouvre l'app et connecte-toi à claude.ai **avec ton e-mail** et le code reçu.
   Tape le code dans l'app plutôt que de cliquer sur le lien du mail, qui ouvrirait Chrome.

Pour une mise à jour : reviens dans Releases, télécharge la nouvelle APK et installe-la par-dessus (tu restes connecté).

## Ajouter une app

Dans `app/build.gradle.kts`, ajoute un bloc dans `productFlavors` (nom, lien), puis son icône dans
`app/src/<nom>/res/` (même structure que `app/src/matin/res/`).

La clé `app/frequence.keystore` signe les APK. Garde le dépôt privé.

## Logos des apps Coda

Les sources des logos (SVG et PNG) sont dans `logos/`. `logos/generer.py` les régénère ;
les icônes Android (`app/src/<nom>/res/drawable-nodpi/ic_launcher_fg.png` et `ic_launcher_bg.png`)
en sont tirées, le motif réduit à 62 % pour tenir dans la zone visible du masque.
`logos/charpente.svg`, `logos/socle.svg`, `logos/mue.svg` et `logos/nid.svg` sont les sources des logos de Charpente, Socle, Mue et Fréquence Nid (hors `generer.py`).

## Collecte de Fréquence Nid

`tools/nid/collecte.py` interroge chaque matin Bien'ici, Orpi, Laforêt, Foncia et Locservice (`sources.py`), fusionne les doublons (T2/T3 à Nice, 1 100 € CC max, sans colocation), garde l'hypercentre et le Port
autour du 12 avenue Félix Faure (Vieux-Nice exclu), note les annonces et prépare leurs photos. La tâche planifiée l'exécute puis écrit
les nouvelles annonces dans la base de l'app.

## Fréquence 42

Planning 42 jusqu'au diplôme (journées modulables, semaines école/maison, projets, points de correction).
Code de la page : `sources/frequence-42/index.html`. Logo synthwave : `logos/f42.svg`, régénéré par `logos/f42.py` (puis `rsvg-convert`).

## Fréquence 2027

Faits sourcés et programmes pour la présidentielle de 2027. Logo : `logos/f2027.svg`, régénéré par `logos/f2027.py`
(cocarde brouillée par une onde, le 7 en éclair), puis `rsvg-convert` pour les deux calques de l'icône.

## Atelier IT

Parcours d'installation informatique : une fiche par manip, commandes, pannes et questions à Claude.
Logo : `logos/atelier.svg`, régénéré par `logos/atelier.py` (une baie de serveurs, IT et un curseur de terminal),
puis `rsvg-convert` pour les deux calques de l'icône.

## Aurum

Budget, abonnements et achats. Logo : `logos/aurum.svg`, régénéré par `logos/aurum.py`
(trois jauges en orbite autour d'une pièce), puis `rsvg-convert` pour les deux calques de l'icône.

## Ogre stellaire

Le jeu spatial. L'APK ouvre la page du jeu : ses mises à jour y arrivent sans réinstaller.
Logo : `logos/ogre.svg`, régénéré par `logos/ogre.py` (Ratounet, le héros, grignote une planète ; `logos/ratounet.svg` : le personnage seul),
puis `rsvg-convert` pour les deux calques de l'icône.
