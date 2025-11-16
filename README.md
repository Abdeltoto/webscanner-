# 🔍 Web Scanner Pro - Analyseur de Site Web Complet

Un outil Python **ultra-puissant** pour analyser et découvrir **TOUTES** les caractéristiques techniques d'un site web. Génère un rapport professionnel en Markdown.

## 🎯 Fonctionnalités Complètes

### 👤 **WHOIS & Propriétaire du Domaine**
- 📅 Date de création, expiration, âge du domaine
- 🏢 Bureau d'enregistrement (Registrar)
- 👤 Informations sur le propriétaire (si publiques)
- 📧 Emails de contact
- 🔐 Statut du domaine et protections
- 🌐 Name servers et DNSSEC

### 🌍 **Informations d'hébergement**
- 📍 Adresse IP et géolocalisation (pays, ville, coordonnées GPS)
- 🏢 Fournisseur d'hébergement (OVH, AWS, Azure, etc.)
- 🌐 ISP et organisation
- 🔍 Hostname et infrastructure

### 🔐 **Sécurité Avancée**
- 🛡️ Score de sécurité (A+ à D)
- 🔒 En-têtes de sécurité (HSTS, CSP, X-Frame-Options, etc.)
- 🚨 Vulnérabilités détectées (fichiers sensibles exposés)
- 📚 Librairies obsolètes
- 🍪 Analyse des cookies (Secure, HttpOnly, SameSite)
- 🔓 Directory listing
- 🔐 Certificat SSL/TLS complet

### ⚡ **Performance**
- ⏱️ Temps de réponse
- 📏 Taille de la page
- 🗜️ Compression (gzip/brotli)
- 💾 Cache-Control

### 💻 **Technologies Détectées**
- 🎨 CMS/Plateforme (WordPress, Joomla, Shopify, etc.)
- ⚡ Frameworks JavaScript (React, Vue.js, Angular, jQuery)
- 🌐 CDN (Cloudflare, AWS CloudFront, etc.)
- 🎨 Frameworks CSS (Tailwind, Bootstrap, etc.)
- ✨ Librairies d'animation (GSAP, Lottie, AOS)
- 🔧 Technologies backend (HTTP/2, WebSockets, PWA, GraphQL)
- 🖋️ Sources de polices (Google Fonts, Adobe Fonts)

### 🌐 **DNS & Infrastructure**
- 📧 Enregistrements MX (serveurs mail)
- 🌐 Enregistrements NS (nameservers)
- 📝 Enregistrements TXT (SPF, DMARC)
- 🌍 Support IPv6

### 📱 **SEO & Compatibilité**
- 📱 Responsive design
- 🤖 robots.txt et sitemap.xml
- 🔗 Canonical URL
- 🎨 Favicon
- 📘 Open Graph (Facebook)
- 🐦 Twitter Cards
- 🌐 Support multi-langue (hreflang)

### 📄 **Analyse de Contenu**
- 🖼️ Nombre d'images et images sans alt
- 🔗 Liens internes et externes
- 📊 Ratio texte/HTML
- 🌐 Langue détectée
- 📋 Structure des titres (H1-H6)
- 📧 Emails exposés dans le code source

### 💳 **E-commerce**
- 🛒 Plateforme détectée (WooCommerce, Shopify, Magento)
- 💳 Moyens de paiement (Stripe, PayPal, etc.)
- 🛍️ Panier d'achat

### 🎮 **Expérience Utilisateur (UX)**
- ⚡ Lazy loading
- 🌙 Mode sombre
- ♿ Accessibilité (labels ARIA)
- 🍪 Conformité GDPR (Cookiebot, OneTrust)
- 💬 Chat support (Intercom, Crisp, Zendesk)
- 🎭 Pop-ups détectés

### 📱 **Réseaux Sociaux**
- 🔗 Liens vers profils sociaux
- 📊 Pixels de tracking (Facebook, LinkedIn, TikTok)
- 📈 Badges de confiance (Trustpilot, Google Reviews)

### 📺 **Médias**
- 🎥 Vidéos (YouTube, Vimeo, HTML5)
- 🔊 Lecteurs audio
- 📄 PDFs liés

### 📊 **Analytics & Marketing**
- 📈 Google Analytics, Tag Manager
- 📊 Facebook Pixel, LinkedIn Insight Tag
- 🎯 Autres outils de tracking

## 📦 Installation

1. **Cloner ou télécharger le projet**

2. **Installer les dépendances**

```bash
pip install -r requirements.txt
```

Ou manuellement :

```bash
pip install requests beautifulsoup4 lxml
```

## 🚀 Utilisation

### 🎨 Méthode 1 : Interface Graphique (RECOMMANDÉ) ✨

**Lancement rapide :**

```bash
python web_scanner_gui.py
```

**Ou double-cliquez sur :**
```
lancer_scanner.bat
```

**Fonctionnalités de l'interface :**
- 🌐 Champ de saisie pour l'URL
- 🚀 Bouton "Scanner" pour lancer l'analyse
- ⏹️ Bouton "Arrêter" pour interrompre le scan
- 🗑️ Bouton "Effacer" pour nettoyer la console
- 📊 Zone de type terminal affichant les résultats en temps réel
- 💾 Bouton "Sauvegarder JSON" pour exporter en JSON
- 📄 Bouton "Sauvegarder MD" pour générer le rapport Markdown
- 📈 Barre de progression animée
- ✅ Barre d'état avec messages en temps réel

**Avantages :**
- ✨ Interface intuitive et moderne
- 🎨 Affichage style terminal avec couleurs
- ⚡ Résultats en temps réel
- 💾 Sauvegarde facile en 1 clic
- 🖱️ Pas besoin de modifier le code

---

### 💻 Méthode 2 : Ligne de commande

**Analyse du site par défaut (HRS Solutions) :**

```bash
python web_scanner.py
```

**Analyser un autre site :**

Modifiez la variable `url` dans la fonction `main()` du fichier `web_scanner.py` :

```python
def main():
    url = "https://votre-site.com/"  # Changez l'URL ici
    scanner = WebScanner(url)
    results = scanner.scan()
    scanner.print_results()
    scanner.save_results()
```

---

### 🔧 Méthode 3 : Utiliser comme module Python

```python
from web_scanner import WebScanner

# Créer une instance du scanner
scanner = WebScanner("https://example.com")

# Lancer le scan
results = scanner.scan()

# Afficher les résultats
scanner.print_results()

# Sauvegarder dans un fichier JSON
scanner.save_results('mon_scan.json')

# Sauvegarder dans un fichier Markdown (nouveau ✨)
scanner.save_results_markdown('mon_scan.md')
```

## 📄 Résultats

Le scanner génère trois types de sorties :

1. **Affichage console** : Résultats formatés et lisibles
2. **Fichier JSON** : `scan_results.json` contenant toutes les données brutes
3. **Fichier Markdown** : `scan_results.md` rapport professionnel avec table des matières interactive ✨

### Exemple de sortie console

```
============================================================
📊 RÉSULTATS DU SCAN
============================================================

📌 INFORMATIONS GÉNÉRALES
----------------------------------------
URL: https://hrs-solutions.com/
Domaine: hrs-solutions.com
IP: 185.xxx.xxx.xxx
Status HTTP: 200
Titre: HRS Solutions

🌍 GÉOLOCALISATION
----------------------------------------
Pays: France
Ville: Paris
ISP: OVH SAS
Organisation: OVH

🏢 HÉBERGEMENT
----------------------------------------
Fournisseur(s): OVH

💻 SERVEUR WEB
----------------------------------------
Serveur: Apache

🎨 CMS / PLATEFORME
----------------------------------------
Détecté: WordPress

⚡ FRAMEWORKS JAVASCRIPT
----------------------------------------
jQuery, Bootstrap

🔒 CERTIFICAT SSL
----------------------------------------
Émetteur: Let's Encrypt
Valide jusqu'au: Dec 15 2025
```

## 🛠️ Détails techniques

### Structure du code

- `WebScanner` : Classe principale
  - `get_ip_info()` : Résolution IP et géolocalisation
  - `get_http_headers()` : Analyse des en-têtes HTTP
  - `analyze_html()` : Parsing et analyse du HTML
  - `get_ssl_info()` : Informations SSL/TLS
  - `detect_cdn()` : Détection du CDN
  - `get_dns_info()` : Informations DNS
  - `detect_hosting_provider()` : Identification de l'hébergeur

### APIs utilisées

- **ip-api.com** : Géolocalisation IP (gratuit, pas de clé API requise)

## 📋 Exemples de fichiers générés

### Fichier JSON (scan_results.json)

```json
{
  "url": "https://hrs-solutions.com/",
  "domain": "hrs-solutions.com",
  "ip_address": "46.105.204.20",
  "geolocation": {
    "pays": "France",
    "ville": "Roubaix",
    "isp": "OVH SAS"
  },
  "hosting_provider": ["OVH"],
  "server": "Apache",
  "cms_detected": ["WordPress", "Elementor"],
  "ssl": {
    "issuer": {"organizationName": "Let's Encrypt"}
  }
}
```

### Fichier Markdown (scan_results.md) ✨

Le rapport Markdown inclut :
- 📋 **Table des matières** avec navigation par liens
- 🎨 **Formatage professionnel** avec emojis et structure claire
- 📊 **Tableaux** pour les données SSL
- 🔽 **Sections pliables** pour les listes longues (scripts externes)
- 🌍 **Informations géographiques** avec coordonnées
- 🔒 **Détails de sécurité SSL** en tableau structuré
- 📡 **En-têtes HTTP complets** en format code
- 📦 **Liste complète des scripts** externes détectés

Le rapport est parfait pour :
- Documentation de projet
- Audits de sécurité
- Rapports clients
- Visualisation sur GitHub/GitLab

## ⚠️ Notes importantes

- Le script respecte les bonnes pratiques de scan (timeout, user-agent)
- Certaines informations peuvent ne pas être disponibles selon la configuration du site
- Les résultats de géolocalisation IP sont approximatifs
- Le scan est non-intrusif et n'effectue aucune action malveillante

## 🔧 Personnalisation

Vous pouvez facilement étendre le scanner en ajoutant de nouvelles méthodes d'analyse dans la classe `WebScanner`.

## 📝 Licence

Libre d'utilisation pour des fins éducatives et professionnelles.

---

## 👨‍💻 Auteur

**© 2025 Abdel ATIA - Tous droits réservés**

Développé avec ❤️ par Abdel ATIA

---

## 🤝 Support

Pour toute question ou amélioration, n'hésitez pas à contribuer !

