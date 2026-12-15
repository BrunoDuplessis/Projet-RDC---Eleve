# Projet « Analyse de la performance d'un réseau de chaleur »

Ce projet accompagne le cours « Réseaux de chaleur » de l'option Énergies du cycle ingénieur de l'IMT Albi-Carmaux. Il se compose de 5 notebooks Python à traiter **dans l'ordre** :

| Notebook | Ouvrir dans Colab |
|---|---|
| 1. Modélisation d'une sous-station | [1_SousStation](https://colab.research.google.com/github/BrunoDuplessis/Projet-RDC---Eleve/blob/Projet_2027/1_SousStation.ipynb) |
| 2. Analyse du fonctionnement d'une sous-station | [2_Analyse_SST](https://colab.research.google.com/github/BrunoDuplessis/Projet-RDC---Eleve/blob/Projet_2027/2_Analyse_SST.ipynb) |
| 3. Analyse du modèle de canalisation | [3_Analyse_Canalisation](https://colab.research.google.com/github/BrunoDuplessis/Projet-RDC---Eleve/blob/Projet_2027/3_Analyse_Canalisation.ipynb) |
| 4. Analyse du modèle de centrale de production | [4_Analyse_Production](https://colab.research.google.com/github/BrunoDuplessis/Projet-RDC---Eleve/blob/Projet_2027/4_Analyse_Production.ipynb) |
| 5. Étude de la performance d'un réseau de chaleur | [5_Analyse_réseau](https://colab.research.google.com/github/BrunoDuplessis/Projet-RDC---Eleve/blob/Projet_2027/5_Analyse_r%C3%A9seau.ipynb) |

Deux façons de travailler sont possibles :

- **en ligne avec Google Colab** (recommandé) : rien à installer, un navigateur et un compte Google suffisent ;
- **sur votre ordinateur** avec VS Code ou Jupyter (voir la dernière partie).

---

## Travailler en ligne avec Google Colab

### Ce qu'il vous faut

- un navigateur web récent (Chrome, Firefox, Edge ou Safari) ;
- un compte Google. Si vous n'en avez pas, créez-en un sur [accounts.google.com](https://accounts.google.com).

### Étape 1 : ouvrir le notebook

Cliquez sur le lien du notebook dans le tableau ci-dessus (ou sur le bouton **« Open in Colab »** en haut de chaque notebook). Le notebook s'ouvre dans Google Colab. Connectez-vous à votre compte Google si Colab vous le demande.

### Étape 2 : enregistrer votre propre copie

Le notebook ouvert depuis le lien est celui du dépôt : **vos modifications n'y sont pas enregistrées**. Avant de commencer à travailler :

1. menu **Fichier → Enregistrer une copie dans Drive** ;
2. Colab ouvre votre copie dans un nouvel onglet (son nom commence par « Copie de ») ;
3. **travaillez uniquement dans cette copie** et fermez l'onglet d'origine.

Votre copie se trouve dans votre Google Drive, dans le dossier **Colab Notebooks**. C'est là que vous la retrouverez lors des séances suivantes. Elle est enregistrée automatiquement au fil de votre travail.

### Étape 3 : exécuter la cellule d'installation

La première cellule de code de chaque notebook s'appelle **« Cellule d'installation »**. Elle télécharge les données et les modèles du projet, puis installe les librairies nécessaires.

1. Cliquez sur le bouton ▶ à gauche de cette cellule (ou placez-vous dedans et tapez **Maj + Entrée**).
2. Colab affiche un avertissement indiquant que le notebook n'a pas été créé par Google : cliquez sur **« Exécuter quand même »**.
3. Patientez jusqu'à l'affichage du message `Dossier du projet : /content/Projet-RDC---Eleve` (quelques dizaines de secondes).

**Cette cellule doit être exécutée à chaque nouvelle séance** et chaque fois que vous ouvrez un autre notebook : chaque session Colab démarre sur une machine vierge.

### Étape 4 : exécuter les cellules dans l'ordre

Exécutez ensuite les cellules **de haut en bas, une par une**, avec ▶ ou **Maj + Entrée**. Chaque cellule utilise des variables créées par les précédentes : une cellule sautée provoque une erreur plus loin (`NameError` par exemple).

Pour reprendre un notebook déjà commencé, exécutez la cellule d'installation puis toutes les cellules jusqu'à l'endroit où vous vous êtes arrêté : menu **Exécution → Exécuter les cellules précédentes** depuis la cellule où vous reprenez.

Les figures sont interactives : zoom avec un rectangle tracé à la souris, retour à la vue complète par double-clic, lecture des valeurs au survol.

### Étape 5 : récupérer vos résultats

Les fichiers produits par les notebooks (figures `.html` et `.png`, résultats `.xlsx`) sont enregistrés dans le dossier `Outputs` de la session Colab. **Ils sont effacés à la fin de la session.** Pour les conserver :

1. cliquez sur l'icône **dossier** dans la barre de gauche de Colab ;
2. ouvrez `Projet-RDC---Eleve` puis `Outputs` ;
3. clic droit sur un fichier → **Télécharger**.

Remarque : l'export des figures en image `.png` peut ne pas fonctionner sur Colab. Dans ce cas, un message l'indique et seule la version `.html` est enregistrée ; ouvrez-la dans votre navigateur, elle reste interactive.

### En cas de problème

| Symptôme | Solution |
|---|---|
| `NameError: name '…' is not defined` | Une cellule précédente n'a pas été exécutée : **Exécution → Exécuter les cellules précédentes**. |
| `ModuleNotFoundError` ou `FileNotFoundError` | La cellule d'installation n'a pas été exécutée dans cette session : exécutez-la, puis reprenez les cellules dans l'ordre. |
| La session s'est déconnectée (inactivité ou longue pause) | Votre copie est conservée dans Drive, mais les variables sont perdues : reprenez à l'étape 3. |
| Comportement incohérent après de nombreuses modifications | **Exécution → Redémarrer la session**, puis réexécutez la cellule d'installation et les cellules dans l'ordre. |
| Le notebook 5 semble bloqué | Les simulations du réseau durent plusieurs minutes : une barre de progression s'affiche, patientez. |

### Règles à respecter

- Ne modifiez pas les fichiers des dossiers `Models` et `Images`.
- Dans certains cas, en particulier pour le notebook 5, vous serez invités à modifier des paramètres des modèles qui se trouvent dans le dossier `Inputs` (fichiers Excel). Sur Colab :
  1. dans le panneau **dossier** à gauche, ouvrez `Projet-RDC---Eleve/Inputs`, clic droit sur le fichier → **Télécharger** ;
  2. modifiez-le dans Excel (ou LibreOffice) **en gardant le même nom** ;
  3. clic droit sur le dossier `Inputs` → **Importer**, choisissez votre fichier et acceptez de remplacer l'existant ;
  4. réexécutez les cellules qui lisent ce fichier.

  Le fichier importé est effacé à la fin de la session : conservez votre version modifiée sur votre ordinateur pour la réimporter à la séance suivante.
- Rendez votre travail sous la forme demandée par l'enseignant (par exemple : **Fichier → Télécharger → Télécharger le fichier .ipynb**, ou partage de votre copie Drive).

---

## Autre solution en ligne : Binder

Si Colab n'est pas accessible, chaque notebook propose aussi un bouton **« Ouvrir dans Binder »**, utilisable sans compte. Le démarrage peut prendre quelques minutes et **rien n'est sauvegardé** : téléchargez régulièrement votre notebook (**File → Download**).

---

## Travailler sur votre ordinateur (VS Code ou Jupyter)

Il faut Python 3.10 ou une version plus récente.

1. Récupérez le projet, au choix :
   - téléchargez le [dossier compressé](https://github.com/BrunoDuplessis/Projet-RDC---Eleve/archive/refs/heads/Projet_2027.zip) et décompressez-le ;
   - ou utilisez **Create a new fork** sur GitHub pour travailler sur votre propre dépôt Git.

   **Ne clonez pas directement ce dépôt.**
2. Ouvrez un terminal dans le dossier du projet et créez un environnement virtuel :

   - sous Windows :

     ```bash
     python -m venv venv
     venv\Scripts\activate
     pip install -r requirements.txt
     ```

   - sous macOS / Linux :

     ```bash
     python3 -m venv venv
     source venv/bin/activate
     pip install -r requirements.txt
     ```

3. Ouvrez le dossier du projet dans VS Code, ouvrez un notebook et choisissez l'environnement `venv` comme noyau (bouton **Select Kernel** en haut à droite).
4. Exécutez la cellule d'installation, puis les cellules dans l'ordre. En local, les résultats restent dans le dossier `Outputs`.
