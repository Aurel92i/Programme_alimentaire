# Programme Alimentaire · PWA

Protocole nutritionnel hebdomadaire — **sèche & performance**, halal.
Conçu comme une Progressive Web App (PWA) : installable sur mobile/desktop, consultable hors-ligne.

---

## 📱 Progressive Web App

- **Installable** (bouton natif + prompt `beforeinstallprompt`)
- **Hors-ligne** — service worker avec cache des assets essentiels et page de fallback
- **Manifeste** complet (icônes, raccourcis vers les jours, thème sombre)
- **Responsive** — mobile-first, safe-area iOS, mode standalone détecté

## 🗂️ Structure

```
.
├── index.html              # Page principale (protocole 7 jours)
├── offline.html            # Fallback hors-ligne
├── manifest.webmanifest    # Manifeste PWA
├── sw.js                   # Service worker (cache first + network fallback)
├── icons/
│   ├── favicon.svg
│   ├── favicon-16.png / favicon-32.png
│   ├── icon-192.png / icon-512.png
│   ├── icon-maskable-192.png / icon-maskable-512.png
│   └── apple-touch-icon.png
├── scripts/
│   └── generate_icons.py   # Régénère toutes les icônes PNG
├── .gitignore
└── README.md
```

## 🚀 Lancer en local

Un service worker nécessite un serveur HTTP (il ne tourne pas depuis `file://`).

```bash
# Python (déjà installé)
python -m http.server 8080

# Node
npx serve .
```

Puis ouvrir `http://localhost:8080`.

## 🎨 Régénérer les icônes

```bash
python scripts/generate_icons.py
```

Édite `scripts/generate_icons.py` pour changer couleurs, lettre centrale, forme.

## 🚢 Déploiement

La PWA est 100 % statique. Options recommandées :

- **GitHub Pages** — activer sur la branche `main`, dossier racine
- **Vercel / Netlify** — déploiement automatique à chaque push
- **Cloudflare Pages** — idem

### GitHub Pages (simple)

1. Repo → `Settings` → `Pages`
2. Source : `Deploy from a branch` → `main` → `/ (root)`
3. Sauvegarder. L'URL arrive dans la minute.

> ⚠️ Les PWA nécessitent **HTTPS** — tous les hébergeurs ci-dessus le fournissent par défaut.

## 📝 Contenu du protocole

Plan sur 7 jours calé sur un emploi du temps réel :

| Jour | Activité | Kcal | Protéines |
|---|---|---|---|
| Lundi | Repos / récup post-match | 2220 | 164 g |
| Mardi | Foot club (19h15) | 2410 | 170 g |
| Mercredi | Muscu haut du corps | 2530 | 184 g |
| Jeudi | Foot club (19h15) | 2430 | 167 g |
| Vendredi | Muscu bas du corps | 2400 | 193 g |
| Samedi | Muscu full body léger | 2320 | 183 g |
| Dimanche | Match officiel | 2700 | 165 g |

**Profil :** 88 kg · 1,88 m · ~15 % MG · horizon 8 semaines.
**Moyenne :** ~2 430 kcal/jour · 175 g protéines (1,99 g/kg).
**Note :** jeûne sunnah optionnel certains jours de RTT / repos (hors planning type).

## 📄 Licence

Usage personnel. Libre d'adapter.
