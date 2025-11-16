<div align="center">

# 🔍 Web Scanner Pro

### *Analyseur Complet de Sites Web Nouvelle Génération*

[![Python Version](https://img.shields.io/badge/python-3.7%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-active-success.svg)]()
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/Abdeltoto/webscanner-/graphs/commit-activity)

**Un outil Python ultra-puissant pour analyser et découvrir TOUTES les caractéristiques techniques d'un site web en quelques secondes.**

[🚀 Démarrage Rapide](#-installation) • [📖 Documentation](#-fonctionnalités) • [🎨 Interface GUI](#-interface-graphique) • [📊 Exemples](#-exemples-de-résultats)

---

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png" width="100%">

</div>

## ✨ Points Forts

<table>
<tr>
<td width="50%">

### 🎯 **26 Analyses Différentes**
- ✅ WHOIS & Propriétaire
- ✅ Géolocalisation IP
- ✅ Sécurité SSL/TLS
- ✅ Vulnérabilités
- ✅ Performance
- ✅ SEO & Compatibilité

</td>
<td width="50%">

### 🚀 **Interface Moderne**
- 🎨 GUI intuitive avec Tkinter
- ⚡ Résultats en temps réel
- 💾 Export JSON & Markdown
- 📊 Terminal style Matrix
- 🔄 Multi-threading
- ⏹️ Arrêt instantané

</td>
</tr>
</table>

---

## 📊 Vue d'Ensemble

```ascii
┌─────────────────────────────────────────────────────────────────┐
│  🌐 URL                                                          │
│  ├─ 🔍 Analyse WHOIS      → Propriétaire, Registraire, Âge     │
│  ├─ 🌍 Géolocalisation    → Pays, Ville, ISP, Hébergeur        │
│  ├─ 🔐 Sécurité           → Score A-D, SSL, Headers, Cookies   │
│  ├─ 💻 Technologies       → CMS, Frameworks, CDN, APIs         │
│  ├─ ⚡ Performance        → Temps, Taille, Compression         │
│  ├─ 📱 SEO                → Meta, Open Graph, Sitemap          │
│  ├─ 🎨 Design             → CSS, Animations, Polices           │
│  ├─ 💳 E-commerce         → Plateforme, Paiement, Panier       │
│  ├─ 📊 Analytics          → GA, GTM, Facebook Pixel            │
│  └─ 📄 Rapport            → JSON + Markdown professionnel      │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🎯 Fonctionnalités

<details open>
<summary><b>👤 WHOIS & Propriétaire du Domaine</b></summary>

- 📅 **Dates** : Création, expiration, dernière mise à jour
- ⏰ **Âge du domaine** calculé automatiquement
- 🏢 **Registraire** (Bureau d'enregistrement)
- 👤 **Propriétaire** : Nom, organisation, pays
- 📧 **Emails de contact** du propriétaire
- 🔐 **Statut** du domaine (clientTransferProhibited, etc.)
- 🌐 **Name servers** et DNSSEC
- 🛡️ **Détection protection RGPD** (données masquées)

</details>

<details>
<summary><b>🌍 Informations d'Hébergement</b></summary>

- 📍 **Géolocalisation** : Pays, ville, région, code postal
- 🗺️ **Coordonnées GPS** (latitude/longitude)
- 🏢 **Hébergeur** détecté (OVH, AWS, Azure, Cloudflare, etc.)
- 🌐 **ISP** et organisation
- 🖥️ **Hostname** du serveur
- 📡 **Infrastructure** complète

</details>

<details>
<summary><b>🔐 Sécurité Avancée</b></summary>

- 🎯 **Score de sécurité** : A+ (100%) à D (0%)
- 🛡️ **En-têtes de sécurité** :
  - `Strict-Transport-Security` (HSTS)
  - `Content-Security-Policy` (CSP)
  - `X-Frame-Options` (Clickjacking)
  - `X-Content-Type-Options`
  - `Referrer-Policy`
  - `Permissions-Policy`
  - `X-XSS-Protection`
- 🚨 **Vulnérabilités** :
  - Fichiers sensibles exposés (.git, .env, config.php)
  - Librairies JavaScript obsolètes
  - Directory listing activé
- 🍪 **Cookies analysés** :
  - Attributs Secure / HttpOnly / SameSite
  - Conformité RGPD
- 🔒 **Certificat SSL/TLS** :
  - Émetteur, validité, sujet
  - Algorithme de signature
  - Dates d'expiration

</details>

<details>
<summary><b>⚡ Performance & Optimisation</b></summary>

- ⏱️ **Temps de réponse** (millisecondes)
- 📏 **Taille de la page** (Ko/Mo)
- 🗜️ **Compression** : gzip / brotli
- 💾 **Cache-Control** et headers de cache
- 🚀 **HTTP/2** ou HTTP/1.1

</details>

<details>
<summary><b>💻 Technologies Détectées</b></summary>

- 🎨 **CMS/Plateformes** :
  - WordPress, Joomla, Drupal
  - Shopify, WooCommerce, PrestaShop
  - Wix, Squarespace, Webflow
- ⚡ **Frameworks JavaScript** :
  - React, Vue.js, Angular, Svelte
  - Next.js, Nuxt.js, Gatsby
  - jQuery, Lodash
- 🌐 **CDN** :
  - Cloudflare, AWS CloudFront
  - Akamai, Fastly, Bunny CDN
- 🎨 **CSS Frameworks** :
  - Tailwind CSS, Bootstrap, Foundation
  - Bulma, Material UI
- ✨ **Animations** :
  - GSAP, Lottie, AOS
  - ScrollReveal, Animate.css
- 🔧 **Backend** :
  - GraphQL, REST API
  - WebSockets, Service Workers (PWA)
  - WebAssembly
- 🖋️ **Polices** :
  - Google Fonts, Adobe Fonts
  - Font Awesome, Custom fonts

</details>

<details>
<summary><b>🌐 DNS & Infrastructure</b></summary>

- 📧 **Enregistrements MX** (serveurs mail)
- 🌐 **Enregistrements NS** (nameservers)
- 📝 **Enregistrements TXT** (SPF, DKIM, DMARC)
- 🌍 **Support IPv6** (enregistrements AAAA)

</details>

<details>
<summary><b>📱 SEO & Compatibilité</b></summary>

- 📱 **Design responsive** détecté
- 🤖 **robots.txt** et **sitemap.xml**
- 🔗 **Canonical URL**
- 🎨 **Favicon**
- 📘 **Open Graph** (Facebook)
- 🐦 **Twitter Cards**
- 🌐 **Multi-langue** (balises hreflang)
- 📊 **Structured Data** (Schema.org)

</details>

<details>
<summary><b>📄 Analyse de Contenu</b></summary>

- 🖼️ **Images** : Nombre total, images sans attribut `alt`
- 🔗 **Liens** : Internes vs externes
- 📊 **Ratio texte/HTML**
- 🌐 **Langue** détectée
- 📋 **Structure** des titres (H1-H6)
- 📧 **Emails** exposés dans le code source

</details>

<details>
<summary><b>💳 E-commerce</b></summary>

- 🛒 **Plateformes** :
  - WooCommerce, Shopify, Magento
  - PrestaShop, BigCommerce
- 💳 **Paiement** :
  - Stripe, PayPal, Square
  - Klarna, Apple Pay, Google Pay
- 🛍️ **Panier d'achat** détecté

</details>

<details>
<summary><b>🎮 Expérience Utilisateur (UX)</b></summary>

- ⚡ **Lazy loading** d'images
- 🌙 **Mode sombre** disponible
- ♿ **Accessibilité** (labels ARIA)
- 🍪 **Conformité RGPD** (Cookiebot, OneTrust)
- 💬 **Chat support** (Intercom, Crisp, Zendesk)
- 🎭 **Pop-ups** détectés

</details>

<details>
<summary><b>📊 Analytics & Marketing</b></summary>

- 📈 **Google Analytics**, Tag Manager
- 📊 **Facebook Pixel**, LinkedIn Insight Tag
- 🎯 **Hotjar**, Matomo, Mixpanel
- 🌟 **Badges de confiance** (Trustpilot, Norton, Google Reviews)

</details>

<details>
<summary><b>📺 Médias & Contenus</b></summary>

- 🎥 **Vidéos** (YouTube, Vimeo, HTML5)
- 🔊 **Audio** (lecteurs détectés)
- 📄 **PDFs** liés

</details>

<details>
<summary><b>📜 Conformité Légale</b></summary>

- 📄 **Mentions légales**
- 🍪 **Politique de cookies**
- 🔒 **Politique de confidentialité**
- 📝 **Conditions d'utilisation**
- 📋 **CGV/CGU**

</details>

---

## 📦 Installation

### Prérequis

- **Python 3.7+** installé sur votre système
- **pip** (gestionnaire de paquets Python)

### Installation Rapide

```bash
# 1. Cloner le repository
git clone https://github.com/Abdeltoto/webscanner-.git
cd webscanner-

# 2. Installer les dépendances
pip install -r requirements.txt
```

### Dépendances

```
requests>=2.31.0        # Requêtes HTTP
beautifulsoup4>=4.12.0  # Parsing HTML
lxml>=4.9.0             # Parser XML rapide
dnspython>=2.4.0        # Résolution DNS
python-whois>=0.8.0     # Informations WHOIS
Pillow>=10.0.0          # Traitement d'images
```

---

## 🚀 Utilisation

### 🎨 Interface Graphique (Recommandé)

**Lancement instantané :**

```bash
python web_scanner_gui.py
```

**Ou double-cliquez sur :** `lancer_scanner.bat` (Windows)

<div align="center">

### 📸 Aperçu de l'Interface

```
╔═══════════════════════════════════════════════════════════════════╗
║               🔍 WEB SCANNER PRO - VERSION 2.0                    ║
║                    © 2025 Abdel ATIA                              ║
╚═══════════════════════════════════════════════════════════════════╝

 🌐 URL du site à scanner
 ┌─────────────────────────────────────────────────────────────┐
 │ https://example.com                                          │
 └─────────────────────────────────────────────────────────────┘

 [🚀 Scanner]  [⏹️ Arrêter]  [🗑️ Effacer]

 📊 Résultats du scan
 ┌─────────────────────────────────────────────────────────────┐
 │ > 🔍 Analyse de l'IP...                                      │
 │ > 📡 Récupération des en-têtes HTTP...                       │
 │ > 🔒 Vérification du certificat SSL...                       │
 │ > 🌍 Informations WHOIS...                                   │
 │ > 🌐 Enregistrements DNS...                                  │
 │ > ✅ Scan terminé avec succès !                              │
 │                                                              │
 │ 📌 INFORMATIONS GÉNÉRALES                                    │
 │ URL: https://example.com                                     │
 │ IP: 93.184.216.34                                            │
 │ Registraire: IANA                                            │
 │ Hébergeur: Edgecast Inc.                                     │
 │ ...                                                          │
 └─────────────────────────────────────────────────────────────┘

 ✅ Prêt à scanner  [═══════]  [💾 JSON]  [📄 MD]

 © 2025 Abdel ATIA - Tous droits réservés
```

</div>

#### ✨ Fonctionnalités de l'Interface

| Élément | Description |
|---------|-------------|
| 🌐 **Champ URL** | Saisissez n'importe quelle URL à analyser |
| 🚀 **Scanner** | Lance l'analyse complète du site |
| ⏹️ **Arrêter** | Interrompt le scan en cours |
| 🗑️ **Effacer** | Nettoie la console et affiche le message d'accueil |
| 📊 **Terminal** | Affichage en temps réel style Matrix (fond noir, texte vert) |
| 💾 **Sauvegarder JSON** | Exporte tous les résultats en format JSON |
| 📄 **Sauvegarder MD** | Génère un rapport Markdown professionnel |
| 📈 **Barre de progression** | Animation pendant l'analyse |
| ✅ **Barre d'état** | Messages d'état en temps réel |

---

### 💻 Ligne de Commande

```bash
python web_scanner.py
```

**Personnaliser l'URL à scanner :**

Éditez `web_scanner.py` et modifiez :

```python
def main():
    url = "https://votre-site.com/"  # 👈 Changez l'URL ici
    scanner = WebScanner(url)
    results = scanner.scan()
    scanner.print_results()
    scanner.save_results()
```

---

### 🔧 Utilisation comme Module Python

```python
from web_scanner import WebScanner

# Créer une instance
scanner = WebScanner("https://example.com")

# Lancer le scan complet
results = scanner.scan()

# Afficher dans la console
scanner.print_results()

# Sauvegarder en JSON
scanner.save_results('mon_scan.json')

# Générer un rapport Markdown
scanner.save_results_markdown('mon_rapport.md')

# Accéder aux données brutes
print(f"IP: {results['ip_address']}")
print(f"Registraire: {results['whois']['registrar']}")
print(f"Score sécurité: {results['security_score']['score']}")
```

---

## 📊 Exemples de Résultats

### 📺 Sortie Console

```
============================================================
✅ SCAN TERMINÉ AVEC SUCCÈS !
============================================================

📌 INFORMATIONS GÉNÉRALES
----------------------------------------
URL: https://hrs-solutions.com/
Domaine: hrs-solutions.com
IP: 46.105.204.20
Hostname: cluster020.hosting.cdn.ovh.net
Status HTTP: 200
Registraire: OVH, SAS
Titre: HRS Solutions

🌍 GÉOLOCALISATION
----------------------------------------
Pays: France 🇫🇷
Ville: Roubaix
ISP: OVH SAS
Organisation: OVH SAS

🏢 HÉBERGEMENT
----------------------------------------
Fournisseur(s): OVH

🎨 CMS / PLATEFORME
----------------------------------------
Détecté: WordPress, Elementor, WooCommerce

⚡ FRAMEWORKS JAVASCRIPT
----------------------------------------
jQuery, Angular

🔒 CERTIFICAT SSL
----------------------------------------
Émetteur: Let's Encrypt
Valide jusqu'au: Jan 15 08:30:50 2026 GMT

👤 DOMAINE
----------------------------------------
Âge du domaine: 16 ans et 3 mois
Expire dans: 253 jours

🔐 SÉCURITÉ
----------------------------------------
Score: D (0/7 - 0%)
⚠️  Améliorations recommandées

⚡ PERFORMANCE
----------------------------------------
Temps de réponse: 0.85s
Taille: 171.07 KB
Compression: ✅ Activée

📱 SEO
----------------------------------------
Responsive: ✅
Sitemap: ✅
Robots.txt: ✅
Open Graph: ✅

💳 E-COMMERCE
----------------------------------------
Plateforme: WooCommerce
Paiement: Stripe, PayPal
```

### 📄 Rapport Markdown (Extrait)

Le rapport généré inclut :

- ✅ **Table des matières** interactive
- ✅ **26 sections complètes** avec emojis
- ✅ **Tableaux formatés** (SSL, DNS, etc.)
- ✅ **Sections pliables** pour les longues listes
- ✅ **Statistiques visuelles**
- ✅ **Recommandations de sécurité**
- ✅ **Footer avec copyright**

**Parfait pour :**
- 📋 Documentation projet
- 🔒 Audits de sécurité
- 👥 Rapports clients
- 📊 Présentations
- 💼 Portfolios

### 💾 Export JSON

```json
{
  "url": "https://hrs-solutions.com/",
  "domain": "hrs-solutions.com",
  "ip_address": "46.105.204.20",
  "hostname": "cluster020.hosting.cdn.ovh.net",
  "http_status": 200,
  "whois": {
    "registrar": "OVH, SAS",
    "creation_date": "2009-08-15",
    "domain_age": "16 ans et 3 mois",
    "days_until_expiration": 253,
    "registrant": {
      "country": "Algeria",
      "privacy_protection": "Activée"
    }
  },
  "geolocation": {
    "country": "France",
    "city": "Roubaix",
    "isp": "OVH SAS"
  },
  "hosting_provider": ["OVH"],
  "cms_detected": ["WordPress", "Elementor", "WooCommerce"],
  "javascript_frameworks": ["jQuery", "Angular"],
  "security_score": {
    "score": "D",
    "percentage": 0,
    "details": {
      "hsts": false,
      "csp": false,
      "x_frame_options": false
    }
  },
  "ssl": {
    "issuer": "Let's Encrypt",
    "valid_until": "2026-01-15"
  },
  "performance": {
    "response_time": 0.85,
    "page_size_kb": 171.07,
    "compression": true
  },
  "seo": {
    "responsive": true,
    "sitemap": true,
    "robots_txt": true,
    "open_graph": true
  }
}
```

---

## 🎯 Cas d'Utilisation

<table>
<tr>
<td width="33%">

### 🔍 **Reconnaissance**
- Audit de site web
- Analyse de la concurrence
- Recherche de technologies
- Identification d'hébergement

</td>
<td width="33%">

### 🔒 **Sécurité**
- Détection de vulnérabilités
- Analyse des headers
- Vérification SSL/TLS
- Conformité RGPD

</td>
<td width="33%">

### 📊 **Marketing**
- Stack technique concurrent
- Analyse SEO
- Tracking pixels
- Badges de confiance

</td>
</tr>
</table>

---

## 🛠️ Architecture Technique

### Structure du Projet

```
webscanner-/
├── 📄 web_scanner.py          # Moteur principal (1964 lignes)
├── 🎨 web_scanner_gui.py      # Interface graphique (370 lignes)
├── 📖 README.md               # Documentation (ce fichier)
├── 📘 INTERFACE_GUIDE.md      # Guide détaillé de l'interface
├── 📦 requirements.txt        # Dépendances Python
├── 📜 LICENSE                 # Licence MIT
├── 🚀 lancer_scanner.bat      # Lanceur Windows
├── 🔄 deploy_to_github.bat    # Script de déploiement
├── 🚫 .gitignore              # Fichiers ignorés par Git
├── 📊 scan_results.json       # Résultats JSON (exemple)
└── 📄 scan_results.md         # Rapport Markdown (exemple)
```

### Classes Principales

```python
class WebScanner:
    def __init__(self, url)
    def scan()                          # Lance toutes les analyses
    def get_ip_info()                   # Résolution IP + géoloc
    def get_whois_info()                # Données WHOIS complètes
    def get_http_headers()              # Headers HTTP
    def get_ssl_info()                  # Certificat SSL
    def get_dns_records()               # DNS (MX, NS, TXT, AAAA)
    def detect_hosting_provider()       # Identification hébergeur
    def check_security_headers()        # Score de sécurité
    def check_vulnerabilities()         # Détection vulnérabilités
    def analyze_performance()           # Métriques performance
    def detect_technologies()           # CMS, frameworks, etc.
    def check_seo_features()            # Analyse SEO
    def detect_ecommerce()              # Plateformes e-commerce
    def analyze_content()               # Contenu de la page
    def detect_ux_features()            # Fonctionnalités UX
    def save_results()                  # Export JSON
    def save_results_markdown()         # Génération rapport MD
```

---

## 📈 Statistiques du Projet

<div align="center">

| Métrique | Valeur |
|----------|--------|
| **Lignes de Code** | 2,334 lignes |
| **Fichiers Python** | 2 fichiers principaux |
| **Analyses** | 26 types différents |
| **Dépendances** | 6 packages |
| **Documentation** | 678 lignes |
| **Support** | Windows, Linux, macOS |

</div>

---

## ⚙️ Configuration Avancée

### Personnaliser le User-Agent

```python
scanner = WebScanner("https://example.com")
scanner.headers['User-Agent'] = 'Mozilla/5.0 Custom Scanner'
```

### Modifier le Timeout

```python
scanner = WebScanner("https://example.com")
scanner.timeout = 15  # 15 secondes au lieu de 10
```

### Désactiver la Vérification SSL

```python
import requests
requests.packages.urllib3.disable_warnings()
# Dans get_http_headers(), ajouter verify=False
```

---

## 🔒 Sécurité & Éthique

⚠️ **Utilisation Responsable**

Ce scanner est conçu pour :
- ✅ Analyser **vos propres sites web**
- ✅ Effectuer des **audits autorisés**
- ✅ Rechercher des informations **publiques**
- ✅ Apprendre et **fins éducatives**

❌ **N'utilisez PAS pour :**
- Scanner des sites sans permission
- Effectuer des attaques ou exploiter des vulnérabilités
- Violer les conditions d'utilisation de sites web
- Contourner des protections de sécurité

**Le scanner est 100% non-intrusif :**
- Pas d'injection de code
- Pas de fuzzing
- Pas de force brute
- Respect du `robots.txt`

---

## 🐛 Dépannage

<details>
<summary><b>❌ Erreur "ModuleNotFoundError"</b></summary>

**Solution :**
```bash
pip install -r requirements.txt
```

</details>

<details>
<summary><b>❌ Erreur "UnicodeEncodeError" (Windows)</b></summary>

**Solution :** Le script gère automatiquement l'UTF-8, mais assurez-vous d'utiliser PowerShell ou cmd avec :
```bash
chcp 65001
python web_scanner_gui.py
```

</details>

<details>
<summary><b>❌ Timeout ou "Connection Error"</b></summary>

**Causes possibles :**
- Site inaccessible ou hors ligne
- Firewall bloquant les requêtes
- Restrictions géographiques
- Protection anti-bot (Cloudflare, etc.)

**Solutions :**
- Vérifier l'URL (inclure `https://`)
- Augmenter le timeout dans le code
- Utiliser un VPN si blocage géographique

</details>

<details>
<summary><b>❌ Status HTTP 403 (Accès Interdit)</b></summary>

**Explication :** Le site bloque les scrapers/bots.

**Certaines données seront disponibles :**
- ✅ WHOIS
- ✅ DNS
- ✅ Géolocalisation
- ❌ Contenu HTML (non accessible)

</details>

---

## 🚀 Roadmap & Améliorations Futures

- [ ] Support de plusieurs URLs simultanées
- [ ] Export en PDF avec graphiques
- [ ] API REST pour intégration externe
- [ ] Interface web (Flask/Django)
- [ ] Base de données SQLite pour historique
- [ ] Comparaison de scans dans le temps
- [ ] Alertes automatiques (expiration SSL, etc.)
- [ ] Support Docker
- [ ] Mode "stealth" avec rotation de proxies
- [ ] Génération de rapports personnalisés

---

## 🤝 Contribution

Les contributions sont les bienvenues ! 🎉

### Comment Contribuer

1. **Fork** le projet
2. Créez une **branche** : `git checkout -b feature/AmazingFeature`
3. **Commitez** : `git commit -m 'Add AmazingFeature'`
4. **Pushez** : `git push origin feature/AmazingFeature`
5. Ouvrez une **Pull Request**

### Règles de Contribution

- Code Python propre et commenté
- Respecter la PEP 8
- Ajouter des tests si possible
- Mettre à jour la documentation

---

## 📝 Licence

Ce projet est sous licence **MIT** - voir le fichier [LICENSE](LICENSE) pour plus de détails.

```
MIT License - Copyright (c) 2025 Abdel ATIA

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files...
```

---

## 👨‍💻 Auteur

<div align="center">

### **Abdel ATIA**

**Développeur Passionné | Expert Python & Web Security**

[![GitHub](https://img.shields.io/badge/GitHub-Abdeltoto-black?style=flat&logo=github)](https://github.com/Abdeltoto)
[![Email](https://img.shields.io/badge/Email-Contact-blue?style=flat&logo=gmail)](mailto:abdel.atia@example.com)

**© 2025 Abdel ATIA - Tous droits réservés**

*Développé avec ❤️ et beaucoup de ☕*

</div>

---

## 🌟 Remerciements

Merci aux projets open-source suivants :
- [Requests](https://requests.readthedocs.io/) - HTTP pour humains
- [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/) - Parsing HTML/XML
- [dnspython](https://www.dnspython.org/) - DNS toolkit
- [python-whois](https://github.com/richardpenman/whois) - WHOIS parser

---

## 💬 Support & Contact

<div align="center">

### Besoin d'aide ? Questions ?

**📧 Email :** abdel.atia@example.com

**🐛 Issues :** [GitHub Issues](https://github.com/Abdeltoto/webscanner-/issues)

**💡 Suggestions :** Ouvrez une Discussion sur GitHub

---

### ⭐ Si ce projet vous est utile, n'oubliez pas de lui donner une étoile !

[![Star](https://img.shields.io/github/stars/Abdeltoto/webscanner-?style=social)](https://github.com/Abdeltoto/webscanner-)

---

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png" width="100%">

**Merci d'utiliser Web Scanner Pro ! 🚀**

*Stay curious, stay secure! 🔐*

</div>
