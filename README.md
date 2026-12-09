# PR Sentinel Demo — Expense Tracker API

Projet d'exemple compagnon pour démontrer **PR Sentinel** en action sur GitHub avec l'API **Gemini**.

La branche `main` contient une petite API FastAPI + SQLite propre et testée.
La branche `demo/add-export-and-auth` ajoute une fonctionnalité d'export, de recherche et d'authentification contenant volontairement plusieurs bugs réalistes et failles de sécurité que **PR Sentinel** va analyser et commenter automatiquement à l'ouverture d'une Pull Request.

---

## Comment tester en 4 étapes

### 1. Pousser `pr-sentinel` et `pr-sentinel-demo` sur GitHub

Créez deux dépôts publics (ou privés) sur votre compte GitHub : `pr-sentinel` et `pr-sentinel-demo`.

Dans `pr-sentinel` :
```bash
cd ../pr-sentinel
git remote add origin https://github.com/<VOTRE_COMPTE_GITHUB>/pr-sentinel.git
git push -u origin main
```

### 2. Configurer le workflow de `pr-sentinel-demo`

Éditez `.github/workflows/code-review.yml` et remplacez `<YOUR_GITHUB_USERNAME>` par votre nom d'utilisateur GitHub, puis commitez la modification sur `main`.

### 3. Ajouter votre clé `GEMINI_API_KEY` dans GitHub Secrets

Dans les paramètres du dépôt `pr-sentinel-demo` sur GitHub :
`Settings` → `Secrets and variables` → `Actions` → `New repository secret` :
- **Name** : `GEMINI_API_KEY`
- **Secret** : votre clé Google Gemini API

### 4. Pousser les branches et ouvrir la Pull Request de démo

```bash
git remote add origin https://github.com/<VOTRE_COMPTE_GITHUB>/pr-sentinel-demo.git
git push -u origin main
git push -u origin demo/add-export-and-auth
```

Ouvrez ensuite une Pull Request sur GitHub depuis `demo/add-export-and-auth` vers `main`.
**PR Sentinel** va se déclencher automatiquement et poster :
- Des commentaires **inline** avec blocs de suggestion GitHub sur les lignes problématiques
- Un **commentaire récapitulatif sticky** avec le niveau de risque et le tableau de notes

> Vous pouvez aussi relancer une revue manuellement à tout moment en commentant `/review` sur la PR.

---

## Lancer l'application et les tests en local

```bash
python -m venv .venv
# Windows : .\.venv\Scripts\Activate.ps1
# Linux/macOS : source .venv/bin/activate
pip install -e ".[dev]"
pytest -v
```
