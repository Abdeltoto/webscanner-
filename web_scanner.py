#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Web Scanner - Analyse complète d'un site web
Détecte l'hébergement, les technologies, le CMS, et plus encore
"""

import requests
import socket
import ssl
import json
from urllib.parse import urlparse
from datetime import datetime
import re
from bs4 import BeautifulSoup
import sys
import io
import time
import dns.resolver
import whois
from PIL import Image
from io import BytesIO

# Forcer l'encodage UTF-8 sur Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

class WebScanner:
    def __init__(self, url):
        self.url = url if url.startswith('http') else f'https://{url}'
        self.domain = urlparse(self.url).netloc
        self.results = {
            'url': self.url,
            'domain': self.domain,
            'scan_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
    def get_ip_info(self):
        """Récupère l'adresse IP et les informations associées"""
        print(f"🔍 Analyse de l'IP pour {self.domain}...")
        try:
            ip = socket.gethostbyname(self.domain)
            self.results['ip_address'] = ip
            
            # Géolocalisation IP via une API gratuite
            try:
                geo_response = requests.get(f'http://ip-api.com/json/{ip}', timeout=5)
                if geo_response.status_code == 200:
                    geo_data = geo_response.json()
                    self.results['geolocation'] = {
                        'pays': geo_data.get('country'),
                        'ville': geo_data.get('city'),
                        'region': geo_data.get('regionName'),
                        'isp': geo_data.get('isp'),
                        'organisation': geo_data.get('org'),
                        'latitude': geo_data.get('lat'),
                        'longitude': geo_data.get('lon')
                    }
            except:
                pass
                
            return True
        except Exception as e:
            self.results['ip_error'] = str(e)
            return False
    
    def get_http_headers(self):
        """Analyse les en-têtes HTTP"""
        print(f"📡 Récupération des en-têtes HTTP...")
        try:
            response = requests.get(self.url, timeout=10, allow_redirects=True)
            headers = dict(response.headers)
            
            self.results['http_status'] = response.status_code
            self.results['headers'] = headers
            
            # Détection du serveur web
            if 'Server' in headers:
                self.results['server'] = headers['Server']
            
            # Technologies détectées via les headers
            tech_headers = {
                'X-Powered-By': 'powered_by',
                'X-Generator': 'generator',
                'X-AspNet-Version': 'aspnet_version',
                'X-Drupal-Cache': 'cms',
                'X-Joomla-Version': 'cms_version'
            }
            
            for header, key in tech_headers.items():
                if header in headers:
                    self.results[key] = headers[header]
            
            return response
        except Exception as e:
            self.results['http_error'] = str(e)
            return None
    
    def analyze_html(self, response):
        """Analyse le contenu HTML"""
        print(f"🔎 Analyse du contenu HTML...")
        try:
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Méta tags
            meta_tags = {}
            for meta in soup.find_all('meta'):
                name = meta.get('name') or meta.get('property')
                content = meta.get('content')
                if name and content:
                    meta_tags[name] = content
            
            self.results['meta_tags'] = meta_tags
            
            # Titre
            if soup.title:
                self.results['title'] = soup.title.string
            
            # Détection du CMS/Framework via le code source
            html_content = response.text.lower()
            
            cms_patterns = {
                'WordPress': [r'wp-content', r'wp-includes', r'/wp-json/'],
                'Joomla': [r'joomla', r'/components/com_'],
                'Drupal': [r'drupal', r'sites/default/files'],
                'Prestashop': [r'prestashop', r'/modules/'],
                'Magento': [r'magento', r'/skin/frontend/'],
                'Shopify': [r'shopify', r'cdn.shopify.com'],
                'Wix': [r'wix.com', r'parastorage'],
                'Squarespace': [r'squarespace'],
                'Webflow': [r'webflow'],
                'Elementor': [r'elementor'],
                'Divi': [r'divi-theme']
            }
            
            detected_cms = []
            for cms, patterns in cms_patterns.items():
                for pattern in patterns:
                    if re.search(pattern, html_content):
                        detected_cms.append(cms)
                        break
            
            if detected_cms:
                self.results['cms_detected'] = detected_cms
            
            # JavaScript frameworks
            js_frameworks = {
                'React': [r'react', r'_react'],
                'Vue.js': [r'vue\.js', r'__vue__'],
                'Angular': [r'angular', r'ng-'],
                'jQuery': [r'jquery'],
                'Bootstrap': [r'bootstrap']
            }
            
            detected_js = []
            for framework, patterns in js_frameworks.items():
                for pattern in patterns:
                    if re.search(pattern, html_content):
                        detected_js.append(framework)
                        break
            
            if detected_js:
                self.results['javascript_frameworks'] = detected_js
            
            # Scripts externes (CDN, analytics, etc.)
            scripts = []
            for script in soup.find_all('script', src=True):
                scripts.append(script['src'])
            
            self.results['external_scripts'] = scripts[:20]  # Limiter à 20
            
            # Analytics et tracking
            analytics = []
            if 'google-analytics.com' in html_content or 'gtag' in html_content:
                analytics.append('Google Analytics')
            if 'googletagmanager.com' in html_content:
                analytics.append('Google Tag Manager')
            if 'facebook.com/tr' in html_content:
                analytics.append('Facebook Pixel')
            if 'hotjar' in html_content:
                analytics.append('Hotjar')
            
            if analytics:
                self.results['analytics_tools'] = analytics
            
            # Liens internes/externes
            links = soup.find_all('a', href=True)
            self.results['total_links'] = len(links)
            
        except Exception as e:
            self.results['html_error'] = str(e)
    
    def get_ssl_info(self):
        """Informations sur le certificat SSL"""
        print(f"🔒 Vérification du certificat SSL...")
        try:
            context = ssl.create_default_context()
            with socket.create_connection((self.domain, 443), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=self.domain) as ssock:
                    cert = ssock.getpeercert()
                    
                    self.results['ssl'] = {
                        'issuer': dict(x[0] for x in cert['issuer']),
                        'subject': dict(x[0] for x in cert['subject']),
                        'version': cert['version'],
                        'notBefore': cert['notBefore'],
                        'notAfter': cert['notAfter'],
                        'serialNumber': cert['serialNumber']
                    }
        except Exception as e:
            self.results['ssl_error'] = str(e)
    
    def detect_cdn(self, response):
        """Détecte si un CDN est utilisé"""
        print(f"🌐 Détection du CDN...")
        cdn_patterns = {
            'Cloudflare': ['cloudflare', 'cf-ray'],
            'Akamai': ['akamai'],
            'AWS CloudFront': ['cloudfront'],
            'Fastly': ['fastly'],
            'MaxCDN': ['maxcdn'],
            'KeyCDN': ['keycdn']
        }
        
        headers_str = str(response.headers).lower()
        
        detected_cdn = []
        for cdn, patterns in cdn_patterns.items():
            for pattern in patterns:
                if pattern in headers_str:
                    detected_cdn.append(cdn)
                    break
        
        if detected_cdn:
            self.results['cdn'] = detected_cdn
    
    def get_dns_info(self):
        """Informations DNS"""
        print(f"🌍 Récupération des informations DNS...")
        try:
            # Résolution DNS inverse
            try:
                hostname = socket.gethostbyaddr(self.results.get('ip_address', ''))[0]
                self.results['hostname'] = hostname
            except:
                pass
        except Exception as e:
            self.results['dns_error'] = str(e)
    
    def detect_hosting_provider(self):
        """Détecte le fournisseur d'hébergement"""
        print(f"🏢 Détection du fournisseur d'hébergement...")
        
        hosting_hints = []
        
        # Via ISP/Organisation
        if 'geolocation' in self.results:
            isp = self.results['geolocation'].get('isp', '').lower()
            org = self.results['geolocation'].get('organisation', '').lower()
            
            hosting_providers = {
                'OVH': ['ovh'],
                'AWS': ['amazon', 'aws'],
                'Google Cloud': ['google'],
                'Microsoft Azure': ['microsoft', 'azure'],
                'DigitalOcean': ['digitalocean'],
                'Hostinger': ['hostinger'],
                'GoDaddy': ['godaddy'],
                'Bluehost': ['bluehost'],
                'O2switch': ['o2switch'],
                '1&1 IONOS': ['ionos', '1&1']
            }
            
            for provider, keywords in hosting_providers.items():
                for keyword in keywords:
                    if keyword in isp or keyword in org:
                        hosting_hints.append(provider)
                        break
        
        # Via hostname
        if 'hostname' in self.results:
            hostname = self.results['hostname'].lower()
            for provider, keywords in hosting_providers.items():
                for keyword in keywords:
                    if keyword in hostname:
                        hosting_hints.append(provider)
                        break
        
        if hosting_hints:
            self.results['hosting_provider'] = list(set(hosting_hints))
    
    def check_security_headers(self, response):
        """Analyse les en-têtes de sécurité"""
        print(f"🔐 Analyse des en-têtes de sécurité...")
        
        security_headers = {
            'Strict-Transport-Security': 'HSTS',
            'X-Frame-Options': 'Clickjacking Protection',
            'X-Content-Type-Options': 'MIME Sniffing Protection',
            'Content-Security-Policy': 'CSP',
            'X-XSS-Protection': 'XSS Protection',
            'Referrer-Policy': 'Referrer Policy',
            'Permissions-Policy': 'Permissions Policy'
        }
        
        security_info = {}
        score = 0
        max_score = len(security_headers)
        
        for header, name in security_headers.items():
            if header in response.headers:
                security_info[name] = {
                    'present': True,
                    'value': response.headers[header]
                }
                score += 1
            else:
                security_info[name] = {'present': False}
        
        # Calcul du score
        percentage = (score / max_score) * 100
        if percentage >= 85:
            grade = 'A+'
        elif percentage >= 70:
            grade = 'A'
        elif percentage >= 50:
            grade = 'B'
        elif percentage >= 30:
            grade = 'C'
        else:
            grade = 'D'
        
        self.results['security'] = {
            'headers': security_info,
            'score': f"{score}/{max_score}",
            'percentage': f"{percentage:.0f}%",
            'grade': grade
        }
    
    def analyze_performance(self, response):
        """Analyse les performances du site"""
        print(f"⚡ Analyse des performances...")
        
        performance = {}
        
        # Temps de réponse
        if hasattr(response, 'elapsed'):
            performance['response_time'] = f"{response.elapsed.total_seconds():.2f}s"
        
        # Taille de la page
        content_length = len(response.content)
        performance['page_size'] = self._format_bytes(content_length)
        
        # Compression
        if 'Content-Encoding' in response.headers:
            performance['compression'] = response.headers['Content-Encoding']
        else:
            performance['compression'] = 'None'
        
        # Cache
        if 'Cache-Control' in response.headers:
            performance['cache_control'] = response.headers['Cache-Control']
        
        self.results['performance'] = performance
    
    def _format_bytes(self, bytes):
        """Formate les octets en format lisible"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes < 1024.0:
                return f"{bytes:.2f} {unit}"
            bytes /= 1024.0
        return f"{bytes:.2f} TB"
    
    def get_dns_records(self):
        """Récupère les enregistrements DNS avancés"""
        print(f"🌐 Récupération des enregistrements DNS...")
        
        dns_records = {}
        
        try:
            # Enregistrements MX (Mail)
            try:
                mx_records = dns.resolver.resolve(self.domain, 'MX')
                dns_records['MX'] = [str(r.exchange) for r in mx_records]
            except:
                dns_records['MX'] = []
            
            # Enregistrements NS (Nameservers)
            try:
                ns_records = dns.resolver.resolve(self.domain, 'NS')
                dns_records['NS'] = [str(r) for r in ns_records]
            except:
                dns_records['NS'] = []
            
            # Enregistrements TXT (SPF, DMARC, etc.)
            try:
                txt_records = dns.resolver.resolve(self.domain, 'TXT')
                dns_records['TXT'] = [str(r) for r in txt_records]
            except:
                dns_records['TXT'] = []
            
            # Support IPv6
            try:
                aaaa_records = dns.resolver.resolve(self.domain, 'AAAA')
                dns_records['IPv6'] = [str(r) for r in aaaa_records]
            except:
                dns_records['IPv6'] = []
            
            self.results['dns_records'] = dns_records
        except Exception as e:
            self.results['dns_records_error'] = str(e)
    
    def check_seo_features(self, soup, response):
        """Vérifie les fonctionnalités SEO"""
        print(f"📱 Analyse SEO et compatibilité...")
        
        seo = {}
        
        # Open Graph
        og_tags = {}
        for meta in soup.find_all('meta', property=re.compile(r'^og:')):
            og_tags[meta.get('property')] = meta.get('content')
        if og_tags:
            seo['open_graph'] = og_tags
        
        # Twitter Cards
        twitter_tags = {}
        for meta in soup.find_all('meta', attrs={'name': re.compile(r'^twitter:')}):
            twitter_tags[meta.get('name')] = meta.get('content')
        if twitter_tags:
            seo['twitter_cards'] = twitter_tags
        
        # Favicon
        favicon = soup.find('link', rel=re.compile(r'icon', re.I))
        if favicon:
            seo['favicon'] = favicon.get('href')
        
        # Canonical
        canonical = soup.find('link', rel='canonical')
        if canonical:
            seo['canonical'] = canonical.get('href')
        
        # Responsive
        viewport = soup.find('meta', attrs={'name': 'viewport'})
        seo['responsive'] = bool(viewport)
        
        # Vérification robots.txt
        try:
            robots_url = f"{self.url.rstrip('/')}/robots.txt"
            robots_response = requests.get(robots_url, timeout=5)
            seo['robots_txt'] = robots_response.status_code == 200
        except:
            seo['robots_txt'] = False
        
        # Vérification sitemap.xml
        try:
            sitemap_url = f"{self.url.rstrip('/')}/sitemap.xml"
            sitemap_response = requests.get(sitemap_url, timeout=5)
            seo['sitemap_xml'] = sitemap_response.status_code == 200
        except:
            seo['sitemap_xml'] = False
        
        self.results['seo'] = seo
    
    def detect_social_media(self, soup, html_content):
        """Détecte les réseaux sociaux et outils de tracking"""
        print(f"📊 Détection des réseaux sociaux et tracking...")
        
        social = {}
        
        # Liens sociaux
        social_links = {}
        social_patterns = {
            'facebook': r'facebook\.com',
            'twitter': r'twitter\.com|x\.com',
            'linkedin': r'linkedin\.com',
            'instagram': r'instagram\.com',
            'youtube': r'youtube\.com',
            'tiktok': r'tiktok\.com'
        }
        
        for platform, pattern in social_patterns.items():
            links = soup.find_all('a', href=re.compile(pattern))
            if links:
                social_links[platform] = links[0].get('href')
        
        if social_links:
            social['links'] = social_links
        
        # Pixels de tracking
        tracking = []
        if 'facebook.com/tr' in html_content or 'fbq(' in html_content:
            tracking.append('Facebook Pixel')
        if 'linkedin.com/px' in html_content:
            tracking.append('LinkedIn Insight Tag')
        if 'tiktok.com/i18n/pixel' in html_content:
            tracking.append('TikTok Pixel')
        if 'snap.licdn.com' in html_content:
            tracking.append('LinkedIn Ads')
        
        if tracking:
            social['tracking_pixels'] = tracking
        
        # Chat/Support
        chat_tools = []
        if 'intercom' in html_content:
            chat_tools.append('Intercom')
        if 'crisp' in html_content:
            chat_tools.append('Crisp')
        if 'zendesk' in html_content:
            chat_tools.append('Zendesk')
        if 'tawk.to' in html_content:
            chat_tools.append('Tawk.to')
        if 'drift' in html_content:
            chat_tools.append('Drift')
        
        if chat_tools:
            social['chat_support'] = chat_tools
        
        if social:
            self.results['social_media'] = social
    
    def get_whois_info(self):
        """Récupère les informations WHOIS complètes du domaine"""
        print(f"🌍 Récupération des informations WHOIS...")
        
        try:
            domain_info = whois.whois(self.domain)
            
            whois_data = {}
            
            # === DATES ===
            if domain_info.creation_date:
                if isinstance(domain_info.creation_date, list):
                    creation = domain_info.creation_date[0]
                else:
                    creation = domain_info.creation_date
                whois_data['creation_date'] = str(creation)
                
                # Calculer l'âge du domaine
                if creation:
                    try:
                        # Retirer la timezone pour éviter les erreurs
                        if hasattr(creation, 'replace'):
                            creation_naive = creation.replace(tzinfo=None)
                        else:
                            creation_naive = creation
                        
                        age = datetime.now() - creation_naive
                        years = age.days // 365
                        months = (age.days % 365) // 30
                        whois_data['domain_age'] = f"{years} ans et {months} mois" if years > 0 else f"{age.days} jours"
                    except:
                        pass
            
            if domain_info.expiration_date:
                if isinstance(domain_info.expiration_date, list):
                    expiration = domain_info.expiration_date[0]
                else:
                    expiration = domain_info.expiration_date
                whois_data['expiration_date'] = str(expiration)
                
                # Jours restants avant expiration
                if expiration:
                    try:
                        # Retirer la timezone pour éviter les erreurs
                        if hasattr(expiration, 'replace'):
                            expiration_naive = expiration.replace(tzinfo=None)
                        else:
                            expiration_naive = expiration
                        
                        days_left = (expiration_naive - datetime.now()).days
                        whois_data['days_until_expiration'] = days_left
                    except:
                        pass
            
            if domain_info.updated_date:
                if isinstance(domain_info.updated_date, list):
                    updated = domain_info.updated_date[0]
                else:
                    updated = domain_info.updated_date
                whois_data['last_updated'] = str(updated)
            
            # === REGISTRAR (Bureau d'enregistrement) ===
            if domain_info.registrar:
                whois_data['registrar'] = domain_info.registrar
            
            if hasattr(domain_info, 'registrar_url') and domain_info.registrar_url:
                whois_data['registrar_url'] = domain_info.registrar_url
            
            # === PROPRIÉTAIRE (Registrant) ===
            registrant = {}
            
            if hasattr(domain_info, 'name') and domain_info.name:
                registrant['name'] = domain_info.name
            
            if hasattr(domain_info, 'org') and domain_info.org:
                registrant['organization'] = domain_info.org
            
            if hasattr(domain_info, 'emails') and domain_info.emails:
                if isinstance(domain_info.emails, list):
                    registrant['emails'] = domain_info.emails
                else:
                    registrant['emails'] = [domain_info.emails]
            
            if hasattr(domain_info, 'address') and domain_info.address:
                registrant['address'] = domain_info.address
            
            if hasattr(domain_info, 'city') and domain_info.city:
                registrant['city'] = domain_info.city
            
            if hasattr(domain_info, 'state') and domain_info.state:
                registrant['state'] = domain_info.state
            
            if hasattr(domain_info, 'zipcode') and domain_info.zipcode:
                registrant['zipcode'] = domain_info.zipcode
            
            if hasattr(domain_info, 'country') and domain_info.country:
                registrant['country'] = domain_info.country
            
            if registrant:
                # Vérifier si les données sont protégées/masquées
                is_protected = False
                for key, value in registrant.items():
                    if isinstance(value, str) and ('redacted' in value.lower() or 'privacy' in value.lower() or 'protected' in value.lower()):
                        is_protected = True
                        break
                
                if is_protected:
                    whois_data['privacy_protection'] = 'Activée (Données masquées pour protection RGPD)'
                
                whois_data['registrant'] = registrant
            
            # === STATUT DU DOMAINE ===
            if domain_info.status:
                if isinstance(domain_info.status, list):
                    whois_data['status'] = domain_info.status
                else:
                    whois_data['status'] = [domain_info.status]
            
            # === NAME SERVERS ===
            if domain_info.name_servers:
                if isinstance(domain_info.name_servers, list):
                    whois_data['name_servers'] = domain_info.name_servers
                else:
                    whois_data['name_servers'] = [domain_info.name_servers]
            
            # === DNSSEC ===
            if hasattr(domain_info, 'dnssec') and domain_info.dnssec:
                whois_data['dnssec'] = domain_info.dnssec
            
            # === AUTRES INFORMATIONS ===
            # Whois Server
            if hasattr(domain_info, 'whois_server') and domain_info.whois_server:
                whois_data['whois_server'] = domain_info.whois_server
            
            if whois_data:
                self.results['whois'] = whois_data
        except Exception as e:
            self.results['whois_error'] = str(e)
    
    def detect_design_technologies(self, soup, html_content):
        """Détecte les technologies de design et UX"""
        print(f"🎨 Détection des technologies de design...")
        
        design = {}
        
        # CSS Frameworks
        css_frameworks = []
        if 'tailwind' in html_content.lower():
            css_frameworks.append('Tailwind CSS')
        if 'bootstrap' in html_content.lower():
            css_frameworks.append('Bootstrap')
        if 'bulma' in html_content.lower():
            css_frameworks.append('Bulma')
        if 'foundation' in html_content.lower():
            css_frameworks.append('Foundation')
        
        if css_frameworks:
            design['css_frameworks'] = css_frameworks
        
        # Animation libraries
        animations = []
        if 'aos' in html_content.lower():
            animations.append('AOS (Animate On Scroll)')
        if 'gsap' in html_content.lower():
            animations.append('GSAP')
        if 'lottie' in html_content.lower():
            animations.append('Lottie')
        if 'anime.js' in html_content.lower():
            animations.append('Anime.js')
        
        if animations:
            design['animation_libraries'] = animations
        
        # Fonts
        fonts = []
        google_fonts = soup.find_all('link', href=re.compile(r'fonts\.googleapis\.com'))
        if google_fonts:
            fonts.append('Google Fonts')
        
        if 'typekit' in html_content or 'fonts.adobe.com' in html_content:
            fonts.append('Adobe Fonts')
        
        if fonts:
            design['font_sources'] = fonts
        
        if design:
            self.results['design'] = design
    
    def check_vulnerabilities(self, soup, response):
        """Vérifie les vulnérabilités et fichiers sensibles"""
        print(f"🛡️ Vérification des vulnérabilités...")
        
        vulnerabilities = {}
        exposed_files = []
        
        # Fichiers sensibles à vérifier
        sensitive_files = [
            '.git/config',
            '.env',
            'wp-config.php.bak',
            'config.php',
            '.htaccess',
            'phpinfo.php',
            'readme.html',
            '.DS_Store',
            'composer.json',
            'package.json'
        ]
        
        for file in sensitive_files:
            try:
                test_url = f"{self.url.rstrip('/')}/{file}"
                test_response = requests.get(test_url, timeout=3)
                if test_response.status_code == 200:
                    exposed_files.append(file)
            except:
                pass
        
        if exposed_files:
            vulnerabilities['exposed_files'] = exposed_files
        
        # Vérifier les versions obsolètes
        outdated = []
        html_content = response.text.lower()
        
        # jQuery version
        jquery_match = re.search(r'jquery[/-](\d+\.\d+\.\d+)', html_content)
        if jquery_match:
            version = jquery_match.group(1)
            if version < '3.5.0':
                outdated.append(f'jQuery {version} (obsolète)')
        
        # WordPress version
        wp_version = re.search(r'wp-includes.*ver=(\d+\.\d+\.?\d*)', html_content)
        if wp_version:
            vulnerabilities['wordpress_version'] = wp_version.group(1)
        
        if outdated:
            vulnerabilities['outdated_libraries'] = outdated
        
        # Vérifier Directory Listing
        try:
            dir_test = requests.get(f"{self.url.rstrip('/')}/wp-content/uploads/", timeout=3)
            if 'Index of' in dir_test.text:
                vulnerabilities['directory_listing'] = True
        except:
            pass
        
        if vulnerabilities:
            self.results['vulnerabilities'] = vulnerabilities
    
    def analyze_cookies(self, response):
        """Analyse les cookies de sécurité"""
        print(f"🍪 Analyse des cookies...")
        
        if response.cookies:
            cookies_info = []
            for cookie in response.cookies:
                cookie_data = {
                    'name': cookie.name,
                    'secure': cookie.secure,
                    'httponly': cookie.has_nonstandard_attr('HttpOnly'),
                    'samesite': cookie.get_nonstandard_attr('SameSite', 'None')
                }
                cookies_info.append(cookie_data)
            
            self.results['cookies'] = cookies_info
    
    def analyze_content(self, soup, response):
        """Analyse approfondie du contenu"""
        print(f"🔍 Analyse du contenu...")
        
        content = {}
        
        # Images
        images = soup.find_all('img')
        content['images_count'] = len(images)
        
        # Images sans alt (mauvais pour SEO/accessibilité)
        images_no_alt = [img for img in images if not img.get('alt')]
        if images_no_alt:
            content['images_without_alt'] = len(images_no_alt)
        
        # Liens
        links = soup.find_all('a', href=True)
        internal_links = []
        external_links = []
        
        for link in links:
            href = link.get('href', '')
            if href.startswith('http'):
                if self.domain in href:
                    internal_links.append(href)
                else:
                    external_links.append(href)
        
        content['internal_links'] = len(internal_links)
        content['external_links'] = len(external_links)
        
        # Ratio texte/HTML
        text_content = soup.get_text()
        text_length = len(text_content.strip())
        html_length = len(response.text)
        content['text_to_html_ratio'] = f"{(text_length/html_length*100):.1f}%"
        
        # Langue détectée
        html_tag = soup.find('html')
        if html_tag and html_tag.get('lang'):
            content['language'] = html_tag.get('lang')
        
        # Headings structure (H1, H2, etc.)
        headings = {}
        for i in range(1, 7):
            h_tags = soup.find_all(f'h{i}')
            if h_tags:
                headings[f'h{i}'] = len(h_tags)
        if headings:
            content['headings'] = headings
        
        self.results['content_analysis'] = content
    
    def detect_emails(self, soup, response):
        """Détecte les emails exposés"""
        print(f"📧 Recherche d'emails exposés...")
        
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, response.text)
        
        if emails:
            unique_emails = list(set(emails))
            self.results['exposed_emails'] = unique_emails
    
    def detect_media(self, soup, response):
        """Détecte les médias (vidéos, PDFs, etc.)"""
        print(f"📺 Détection des médias...")
        
        media = {}
        html_content = response.text.lower()
        
        # Vidéos
        videos = []
        if 'youtube.com' in html_content or 'youtu.be' in html_content:
            videos.append('YouTube')
        if 'vimeo.com' in html_content:
            videos.append('Vimeo')
        if 'dailymotion.com' in html_content:
            videos.append('Dailymotion')
        
        video_tags = soup.find_all('video')
        if video_tags:
            videos.append(f'HTML5 Video ({len(video_tags)})')
        
        if videos:
            media['videos'] = videos
        
        # PDFs
        pdf_links = soup.find_all('a', href=re.compile(r'\.pdf$', re.I))
        if pdf_links:
            media['pdf_count'] = len(pdf_links)
        
        # Audio
        audio_tags = soup.find_all('audio')
        if audio_tags:
            media['audio_players'] = len(audio_tags)
        
        if media:
            self.results['media'] = media
    
    def detect_ecommerce(self, soup, html_content):
        """Détecte les plateformes e-commerce et paiement"""
        print(f"💳 Détection e-commerce...")
        
        ecommerce = {}
        
        # Plateformes de paiement
        payment_platforms = []
        if 'stripe' in html_content:
            payment_platforms.append('Stripe')
        if 'paypal' in html_content:
            payment_platforms.append('PayPal')
        if 'braintree' in html_content:
            payment_platforms.append('Braintree')
        if 'square' in html_content:
            payment_platforms.append('Square')
        if 'adyen' in html_content:
            payment_platforms.append('Adyen')
        
        if payment_platforms:
            ecommerce['payment_platforms'] = payment_platforms
        
        # Plateformes e-commerce
        if 'woocommerce' in html_content:
            ecommerce['platform'] = 'WooCommerce'
        elif 'shopify' in html_content:
            ecommerce['platform'] = 'Shopify'
        elif 'magento' in html_content:
            ecommerce['platform'] = 'Magento'
        
        # Panier
        if 'cart' in html_content or 'panier' in html_content:
            ecommerce['shopping_cart'] = True
        
        if ecommerce:
            self.results['ecommerce'] = ecommerce
    
    def detect_ux_features(self, soup, html_content):
        """Détecte les fonctionnalités UX"""
        print(f"🎮 Analyse UX...")
        
        ux = {}
        
        # Pop-ups / Modales
        if 'modal' in html_content or 'popup' in html_content:
            ux['popups_detected'] = True
        
        # GDPR / Cookie Consent
        gdpr_tools = []
        if 'cookiebot' in html_content:
            gdpr_tools.append('Cookiebot')
        if 'onetrust' in html_content:
            gdpr_tools.append('OneTrust')
        if 'cookie-consent' in html_content or 'cookieconsent' in html_content:
            gdpr_tools.append('Cookie Consent Banner')
        
        if gdpr_tools:
            ux['gdpr_compliance'] = gdpr_tools
        
        # Lazy loading
        if 'lazy' in html_content or 'data-src' in html_content:
            ux['lazy_loading'] = True
        
        # Mode sombre
        if 'dark-mode' in html_content or 'dark mode' in html_content:
            ux['dark_mode'] = True
        
        # Accessibilité (ARIA)
        aria_labels = soup.find_all(attrs={'aria-label': True})
        if aria_labels:
            ux['aria_labels'] = len(aria_labels)
            ux['accessibility_features'] = True
        
        if ux:
            self.results['ux_features'] = ux
    
    def detect_backend_tech(self, response, html_content):
        """Détecte les technologies backend avancées"""
        print(f"⚙️ Détection technologies backend...")
        
        backend = {}
        
        # HTTP version
        if hasattr(response.raw, 'version'):
            http_version = response.raw.version
            if http_version == 11:
                backend['http_version'] = 'HTTP/1.1'
            elif http_version == 20:
                backend['http_version'] = 'HTTP/2'
            elif http_version == 30:
                backend['http_version'] = 'HTTP/3'
        
        # API détectées
        apis = []
        if '/api/' in html_content or 'api.' in html_content:
            apis.append('REST API')
        if 'graphql' in html_content:
            apis.append('GraphQL')
        
        if apis:
            backend['apis'] = apis
        
        # WebSockets
        if 'websocket' in html_content or 'ws://' in html_content or 'wss://' in html_content:
            backend['websockets'] = True
        
        # Service Workers (PWA)
        if 'service-worker' in html_content or 'serviceworker' in html_content:
            backend['service_worker'] = True
            backend['pwa'] = 'Possible'
        
        # Web Assembly
        if 'wasm' in html_content or 'webassembly' in html_content:
            backend['webassembly'] = True
        
        if backend:
            self.results['backend_technologies'] = backend
    
    def detect_multilingual(self, soup):
        """Détecte le support multi-langue"""
        print(f"🌐 Détection multi-langue...")
        
        multilingual = {}
        
        # Hreflang tags
        hreflang_tags = soup.find_all('link', rel='alternate', hreflang=True)
        if hreflang_tags:
            languages = [tag.get('hreflang') for tag in hreflang_tags]
            multilingual['languages'] = languages
            multilingual['multilingual'] = True
        
        if multilingual:
            self.results['multilingual'] = multilingual
    
    def detect_legal_pages(self, soup):
        """Détecte les pages légales"""
        print(f"📄 Vérification des pages légales...")
        
        legal = {}
        
        # Chercher les liens vers les pages légales
        legal_keywords = {
            'privacy': 'Politique de confidentialité',
            'mentions': 'Mentions légales',
            'terms': 'Conditions générales',
            'cookies': 'Politique de cookies',
            'cgv': 'CGV',
            'legal': 'Mentions légales'
        }
        
        found_pages = []
        for link in soup.find_all('a', href=True):
            link_text = link.get_text().lower()
            link_href = link.get('href', '').lower()
            
            for keyword, page_name in legal_keywords.items():
                if keyword in link_text or keyword in link_href:
                    if page_name not in found_pages:
                        found_pages.append(page_name)
        
        if found_pages:
            legal['pages_found'] = found_pages
            self.results['legal_compliance'] = legal
    
    def detect_trust_badges(self, soup, html_content):
        """Détecte les badges de confiance"""
        print(f"🌟 Détection des badges de confiance...")
        
        trust = {}
        badges = []
        
        # Trust badges
        if 'trustpilot' in html_content:
            badges.append('Trustpilot')
        if 'norton' in html_content or 'verisign' in html_content:
            badges.append('Norton Secured')
        if 'mcafee' in html_content:
            badges.append('McAfee Secure')
        if 'google-reviews' in html_content or 'google reviews' in html_content:
            badges.append('Google Reviews')
        
        if badges:
            trust['trust_badges'] = badges
            self.results['trust_indicators'] = trust
    
    def scan(self):
        """Lance toutes les analyses"""
        print(f"\n{'='*60}")
        print(f"🚀 Scan du site: {self.url}")
        print(f"{'='*60}\n")
        
        # 1. IP et géolocalisation
        self.get_ip_info()
        
        # 2. En-têtes HTTP
        response = self.get_http_headers()
        
        if response:
            soup = BeautifulSoup(response.content, 'html.parser')
            html_content = response.text
            
            # 3. Analyse HTML basique
            self.analyze_html(response)
            
            # 4. Détection CDN
            self.detect_cdn(response)
            
            # === NOUVELLES ANALYSES AVANCÉES ===
            
            # 5. Sécurité avancée
            self.check_security_headers(response)
            self.check_vulnerabilities(soup, response)
            self.analyze_cookies(response)
            
            # 6. Performance
            self.analyze_performance(response)
            
            # 7. SEO & Compatibilité
            self.check_seo_features(soup, response)
            
            # 8. Analyse de contenu
            self.analyze_content(soup, response)
            self.detect_emails(soup, response)
            
            # 9. Médias
            self.detect_media(soup, response)
            
            # 10. Réseaux sociaux et tracking
            self.detect_social_media(soup, html_content)
            
            # 11. E-commerce
            self.detect_ecommerce(soup, html_content)
            
            # 12. UX Features
            self.detect_ux_features(soup, html_content)
            
            # 13. Technologies backend
            self.detect_backend_tech(response, html_content)
            
            # 14. Design
            self.detect_design_technologies(soup, html_content)
            
            # 15. Multi-langue
            self.detect_multilingual(soup)
            
            # 16. Pages légales
            self.detect_legal_pages(soup)
            
            # 17. Badges de confiance
            self.detect_trust_badges(soup, html_content)
        
        # 18. SSL
        self.get_ssl_info()
        
        # 19. DNS avancé
        self.get_dns_info()
        self.get_dns_records()
        
        # 20. WHOIS
        self.get_whois_info()
        
        # 21. Hébergement
        self.detect_hosting_provider()
        
        print(f"\n{'='*60}")
        print(f"✅ Scan terminé!")
        print(f"{'='*60}\n")
        
        return self.results
    
    def print_results(self):
        """Affiche les résultats de manière formatée"""
        print("\n" + "="*60)
        print("📊 RÉSULTATS DU SCAN")
        print("="*60 + "\n")
        
        # Informations générales
        print("📌 INFORMATIONS GÉNÉRALES")
        print("-" * 40)
        print(f"URL: {self.results.get('url')}")
        print(f"Domaine: {self.results.get('domain')}")
        print(f"IP: {self.results.get('ip_address', 'N/A')}")
        print(f"Hostname: {self.results.get('hostname', 'N/A')}")
        print(f"Status HTTP: {self.results.get('http_status', 'N/A')}")
        
        # Registraire
        if 'whois' in self.results and 'registrar' in self.results['whois']:
            print(f"Registraire: {self.results['whois']['registrar']}")
        
        print(f"Titre: {self.results.get('title', 'N/A')}")
        
        # Géolocalisation
        if 'geolocation' in self.results:
            print(f"\n🌍 GÉOLOCALISATION")
            print("-" * 40)
            geo = self.results['geolocation']
            print(f"Pays: {geo.get('pays', 'N/A')}")
            print(f"Ville: {geo.get('ville', 'N/A')}")
            print(f"ISP: {geo.get('isp', 'N/A')}")
            print(f"Organisation: {geo.get('organisation', 'N/A')}")
        
        # Hébergement
        if 'hosting_provider' in self.results:
            print(f"\n🏢 HÉBERGEMENT")
            print("-" * 40)
            print(f"Fournisseur(s): {', '.join(self.results['hosting_provider'])}")
        
        # Serveur
        if 'server' in self.results:
            print(f"\n💻 SERVEUR WEB")
            print("-" * 40)
            print(f"Serveur: {self.results['server']}")
        
        # CMS/Plateforme
        if 'cms_detected' in self.results:
            print(f"\n🎨 CMS / PLATEFORME")
            print("-" * 40)
            print(f"Détecté: {', '.join(self.results['cms_detected'])}")
        
        # Technologies
        if 'javascript_frameworks' in self.results:
            print(f"\n⚡ FRAMEWORKS JAVASCRIPT")
            print("-" * 40)
            print(f"{', '.join(self.results['javascript_frameworks'])}")
        
        # CDN
        if 'cdn' in self.results:
            print(f"\n🌐 CDN")
            print("-" * 40)
            print(f"{', '.join(self.results['cdn'])}")
        
        # SSL
        if 'ssl' in self.results:
            print(f"\n🔒 CERTIFICAT SSL")
            print("-" * 40)
            ssl_info = self.results['ssl']
            print(f"Émetteur: {ssl_info['issuer'].get('organizationName', 'N/A')}")
            print(f"Valide jusqu'au: {ssl_info.get('notAfter', 'N/A')}")
        
        # Analytics
        if 'analytics_tools' in self.results:
            print(f"\n📈 OUTILS D'ANALYSE")
            print("-" * 40)
            print(f"{', '.join(self.results['analytics_tools'])}")
        
        # Statistiques
        print(f"\n📊 STATISTIQUES")
        print("-" * 40)
        print(f"Nombre de liens: {self.results.get('total_links', 'N/A')}")
        print(f"Scripts externes: {len(self.results.get('external_scripts', []))}")
        
        # WHOIS & Domaine
        if 'whois' in self.results:
            print(f"\n👤 DOMAINE")
            print("-" * 40)
            whois = self.results['whois']
            if 'domain_age' in whois:
                print(f"Âge du domaine: {whois['domain_age']}")
            if 'days_until_expiration' in whois:
                print(f"Expire dans: {whois['days_until_expiration']} jours")
        
        # Sécurité
        if 'security' in self.results:
            print(f"\n🔐 SÉCURITÉ")
            print("-" * 40)
            print(f"Score: {self.results['security'].get('grade', 'N/A')} ({self.results['security'].get('percentage', 'N/A')})")
        
        # Vulnérabilités
        if 'vulnerabilities' in self.results:
            vuln = self.results['vulnerabilities']
            if vuln.get('exposed_files'):
                print(f"\n⚠️  VULNÉRABILITÉS")
                print("-" * 40)
                print(f"Fichiers exposés: {', '.join(vuln['exposed_files'])}")
        
        # Performance
        if 'performance' in self.results:
            print(f"\n⚡ PERFORMANCE")
            print("-" * 40)
            perf = self.results['performance']
            if 'response_time' in perf:
                print(f"Temps de réponse: {perf['response_time']}")
            if 'page_size' in perf:
                print(f"Taille: {perf['page_size']}")
        
        # SEO
        if 'seo' in self.results:
            seo = self.results['seo']
            print(f"\n📱 SEO")
            print("-" * 40)
            print(f"Responsive: {'✅' if seo.get('responsive') else '❌'}")
            print(f"Sitemap: {'✅' if seo.get('sitemap_xml') else '❌'}")
        
        # E-commerce
        if 'ecommerce' in self.results:
            print(f"\n💳 E-COMMERCE")
            print("-" * 40)
            if 'platform' in self.results['ecommerce']:
                print(f"Plateforme: {self.results['ecommerce']['platform']}")
        
        # UX Features
        if 'ux_features' in self.results:
            ux = self.results['ux_features']
            print(f"\n🎮 UX")
            print("-" * 40)
            if ux.get('lazy_loading'):
                print("✅ Lazy loading activé")
            if ux.get('accessibility_features'):
                print(f"✅ Accessibilité: {ux.get('aria_labels', 0)} labels ARIA")
        
        # Backend
        if 'backend_technologies' in self.results:
            backend = self.results['backend_technologies']
            print(f"\n⚙️  BACKEND")
            print("-" * 40)
            if backend.get('http_version'):
                print(f"HTTP: {backend['http_version']}")
            if backend.get('apis'):
                print(f"API: {', '.join(backend['apis'])}")
        
        # Multi-langue
        if 'multilingual' in self.results and self.results['multilingual'].get('multilingual'):
            print(f"\n🌐 MULTI-LANGUE")
            print("-" * 40)
            if 'languages' in self.results['multilingual']:
                print(f"Langues: {', '.join(self.results['multilingual']['languages'])}")
        
        # Pages légales
        if 'legal_compliance' in self.results and self.results['legal_compliance'].get('pages_found'):
            print(f"\n📜 CONFORMITÉ LÉGALE")
            print("-" * 40)
            print(f"✅ {', '.join(self.results['legal_compliance']['pages_found'])}")
        
        # Design
        if 'design' in self.results:
            design = self.results['design']
            if design.get('animation_libraries') or design.get('font_sources'):
                print(f"\n🎨 DESIGN")
                print("-" * 40)
                if design.get('animation_libraries'):
                    print(f"Animations: {', '.join(design['animation_libraries'])}")
                if design.get('font_sources'):
                    print(f"Polices: {', '.join(design['font_sources'])}")
        
        print("\n" + "="*60)
    
    def save_results(self, filename='scan_results.json'):
        """Sauvegarde les résultats dans un fichier JSON"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False)
        print(f"\n💾 Résultats JSON sauvegardés dans: {filename}")
    
    def save_results_markdown(self, filename='scan_results.md'):
        """Sauvegarde les résultats dans un fichier Markdown"""
        with open(filename, 'w', encoding='utf-8') as f:
            # En-tête
            f.write(f"# 🔍 Rapport d'Analyse Web - {self.domain}\n\n")
            f.write(f"**Date du scan:** {self.results.get('scan_date', 'N/A')}\n\n")
            f.write("---\n\n")
            
            # Table des matières
            f.write("## 📋 Table des matières complète\n\n")
            f.write("1. [📌 Informations générales](#-informations-générales)\n")
            f.write("2. [🌍 Géolocalisation](#-géolocalisation)\n")
            f.write("3. [🏢 Hébergement](#-hébergement)\n")
            f.write("4. [💻 Technologies](#-technologies)\n")
            f.write("5. [🔒 Sécurité SSL](#-sécurité-ssl)\n")
            f.write("6. [📈 Analytics & Marketing](#-analytics--marketing)\n")
            f.write("7. [📊 Statistiques](#-statistiques)\n")
            f.write("8. [📡 En-têtes HTTP](#-en-têtes-http)\n")
            f.write("9. [📦 Scripts externes](#-scripts-externes)\n")
            f.write("10. [👤 WHOIS - Propriétaire du Domaine](#-whois---propriétaire-du-domaine)\n")
            f.write("11. [🌐 Enregistrements DNS](#-enregistrements-dns)\n")
            f.write("12. [🔐 Analyse de sécurité](#-analyse-de-sécurité)\n")
            f.write("13. [🛡️ Vulnérabilités détectées](#️-vulnérabilités-détectées)\n")
            f.write("14. [⚡ Performance](#-performance)\n")
            f.write("15. [📱 SEO & Compatibilité](#-seo--compatibilité)\n")
            f.write("16. [📄 Analyse de contenu](#-analyse-de-contenu)\n")
            f.write("17. [💳 E-commerce](#-e-commerce)\n")
            f.write("18. [🎮 Fonctionnalités UX](#-fonctionnalités-ux)\n")
            f.write("19. [📱 Réseaux sociaux](#-réseaux-sociaux)\n")
            f.write("20. [🎨 Technologies de design](#-technologies-de-design)\n")
            f.write("21. [⚙️ Technologies Backend](#️-technologies-backend)\n")
            f.write("22. [🌐 Support Multi-langue](#-support-multi-langue)\n")
            f.write("23. [📜 Conformité Légale](#-conformité-légale)\n")
            f.write("24. [📧 Emails Exposés](#-emails-exposés)\n")
            f.write("25. [📺 Médias](#-médias)\n")
            f.write("26. [🌟 Indicateurs de Confiance](#-indicateurs-de-confiance)\n\n")
            f.write("---\n\n")
            
            # 1. Informations générales
            f.write("## 📌 Informations générales\n\n")
            f.write(f"- **URL:** `{self.results.get('url', 'N/A')}`\n")
            f.write(f"- **Domaine:** `{self.results.get('domain', 'N/A')}`\n")
            f.write(f"- **Adresse IP:** `{self.results.get('ip_address', 'N/A')}`\n")
            f.write(f"- **Hostname:** `{self.results.get('hostname', 'N/A')}`\n")
            f.write(f"- **Status HTTP:** `{self.results.get('http_status', 'N/A')}`\n")
            
            # Ajouter le registraire si disponible
            if 'whois' in self.results and 'registrar' in self.results['whois']:
                f.write(f"- **Registraire:** {self.results['whois']['registrar']}\n")
            
            f.write(f"- **Titre de la page:** {self.results.get('title', 'N/A')}\n\n")
            
            # 2. Géolocalisation
            if 'geolocation' in self.results:
                f.write("## 🌍 Géolocalisation\n\n")
                geo = self.results['geolocation']
                f.write(f"- **Pays:** {geo.get('pays', 'N/A')} 🇫🇷\n")
                f.write(f"- **Région:** {geo.get('region', 'N/A')}\n")
                f.write(f"- **Ville:** {geo.get('ville', 'N/A')}\n")
                f.write(f"- **ISP:** {geo.get('isp', 'N/A')}\n")
                f.write(f"- **Organisation:** {geo.get('organisation', 'N/A')}\n")
                if geo.get('latitude') and geo.get('longitude'):
                    f.write(f"- **Coordonnées:** {geo.get('latitude', 'N/A')}°N, {geo.get('longitude', 'N/A')}°E\n")
                f.write("\n")
            
            # 3. Hébergement
            f.write("## 🏢 Hébergement\n\n")
            if 'hosting_provider' in self.results:
                f.write(f"**Fournisseur(s) détecté(s):** {', '.join(self.results['hosting_provider'])}\n\n")
            if 'server' in self.results:
                f.write(f"**Serveur web:** {self.results['server']}\n\n")
            if 'powered_by' in self.results:
                f.write(f"**Powered by:** {self.results['powered_by']}\n\n")
            
            # 4. Technologies
            f.write("## 💻 Technologies\n\n")
            
            if 'cms_detected' in self.results:
                f.write("### 🎨 CMS / Plateforme\n\n")
                for cms in self.results['cms_detected']:
                    f.write(f"- ✅ {cms}\n")
                f.write("\n")
            
            if 'javascript_frameworks' in self.results:
                f.write("### ⚡ Frameworks JavaScript\n\n")
                for fw in self.results['javascript_frameworks']:
                    f.write(f"- {fw}\n")
                f.write("\n")
            
            if 'cdn' in self.results:
                f.write("### 🌐 CDN (Content Delivery Network)\n\n")
                for cdn in self.results['cdn']:
                    f.write(f"- {cdn}\n")
                f.write("\n")
            
            # 5. Sécurité SSL
            if 'ssl' in self.results:
                f.write("## 🔒 Sécurité SSL\n\n")
                ssl_info = self.results['ssl']
                f.write("| Propriété | Valeur |\n")
                f.write("|-----------|--------|\n")
                
                issuer = ssl_info.get('issuer', {})
                f.write(f"| **Émetteur** | {issuer.get('organizationName', 'N/A')} |\n")
                f.write(f"| **Pays de l'émetteur** | {issuer.get('countryName', 'N/A')} |\n")
                
                subject = ssl_info.get('subject', {})
                f.write(f"| **Domaine certifié** | {subject.get('commonName', 'N/A')} |\n")
                
                f.write(f"| **Version SSL** | {ssl_info.get('version', 'N/A')} |\n")
                f.write(f"| **Valide depuis** | {ssl_info.get('notBefore', 'N/A')} |\n")
                f.write(f"| **Valide jusqu'au** | {ssl_info.get('notAfter', 'N/A')} |\n")
                f.write(f"| **Numéro de série** | `{ssl_info.get('serialNumber', 'N/A')}` |\n\n")
                
                # Statut du certificat
                f.write("**Statut:** ✅ Certificat SSL valide et actif\n\n")
            
            # 6. Analytics & Marketing
            if 'analytics_tools' in self.results or 'meta_tags' in self.results:
                f.write("## 📈 Analytics & Marketing\n\n")
                
                if 'analytics_tools' in self.results:
                    f.write("### Outils d'analyse détectés\n\n")
                    for tool in self.results['analytics_tools']:
                        f.write(f"- 📊 {tool}\n")
                    f.write("\n")
                
                if 'meta_tags' in self.results:
                    meta = self.results['meta_tags']
                    if meta.get('description'):
                        f.write(f"**Description:** {meta.get('description')}\n\n")
            
            # 7. Statistiques
            f.write("## 📊 Statistiques\n\n")
            f.write(f"- **Nombre total de liens:** {self.results.get('total_links', 'N/A')}\n")
            f.write(f"- **Scripts externes chargés:** {len(self.results.get('external_scripts', []))}\n\n")
            
            # 8. En-têtes HTTP
            if 'headers' in self.results:
                f.write("## 📡 En-têtes HTTP\n\n")
                f.write("```\n")
                for header, value in self.results['headers'].items():
                    f.write(f"{header}: {value}\n")
                f.write("```\n\n")
            
            # 9. Scripts externes
            if 'external_scripts' in self.results and self.results['external_scripts']:
                f.write("## 📦 Scripts externes\n\n")
                f.write("<details>\n")
                f.write("<summary>Cliquez pour voir tous les scripts ({})</summary>\n\n".format(
                    len(self.results['external_scripts'])
                ))
                f.write("```\n")
                for i, script in enumerate(self.results['external_scripts'], 1):
                    f.write(f"{i}. {script}\n")
                f.write("```\n")
                f.write("</details>\n\n")
            
            # 10. WHOIS - Informations sur le propriétaire du domaine
            if 'whois' in self.results:
                f.write("## 👤 WHOIS - Propriétaire du Domaine\n\n")
                whois = self.results['whois']
                
                # Dates et âge du domaine
                f.write("### 📅 Informations temporelles\n\n")
                f.write("| Propriété | Valeur |\n")
                f.write("|-----------|--------|\n")
                if 'creation_date' in whois:
                    f.write(f"| **Date de création** | {whois['creation_date']} |\n")
                if 'domain_age' in whois:
                    f.write(f"| **Âge du domaine** | {whois['domain_age']} |\n")
                if 'expiration_date' in whois:
                    f.write(f"| **Date d'expiration** | {whois['expiration_date']} |\n")
                if 'days_until_expiration' in whois:
                    days = whois['days_until_expiration']
                    emoji = "✅" if days > 90 else ("⚠️" if days > 30 else "🚨")
                    f.write(f"| **Jours avant expiration** | {emoji} {days} jours |\n")
                if 'last_updated' in whois:
                    f.write(f"| **Dernière mise à jour** | {whois['last_updated']} |\n")
                f.write("\n")
                
                # Registrar
                if 'registrar' in whois:
                    f.write("### 🏢 Bureau d'enregistrement\n\n")
                    f.write(f"- **Registrar:** {whois['registrar']}\n")
                    if 'registrar_url' in whois:
                        f.write(f"- **URL:** {whois['registrar_url']}\n")
                    f.write("\n")
                
                # Propriétaire
                if 'registrant' in whois:
                    f.write("### 👤 Informations du propriétaire\n\n")
                    
                    if 'privacy_protection' in whois:
                        f.write(f"🔒 **{whois['privacy_protection']}**\n\n")
                    
                    registrant = whois['registrant']
                    if registrant:
                        for key, value in registrant.items():
                            if value:
                                label = key.replace('_', ' ').title()
                                if isinstance(value, list):
                                    f.write(f"- **{label}:** {', '.join(str(v) for v in value)}\n")
                                else:
                                    f.write(f"- **{label}:** {value}\n")
                        f.write("\n")
                
                # Statut
                if 'status' in whois:
                    f.write("### 🔐 Statut du domaine\n\n")
                    for status in whois['status']:
                        f.write(f"- {status}\n")
                    f.write("\n")
                
                # Name Servers
                if 'name_servers' in whois:
                    f.write("### 🌐 Name Servers\n\n")
                    for ns in whois['name_servers']:
                        f.write(f"- `{ns}`\n")
                    f.write("\n")
                
                # DNSSEC
                if 'dnssec' in whois:
                    f.write(f"**DNSSEC:** {whois['dnssec']}\n\n")
            
            # 11. DNS Records
            if 'dns_records' in self.results:
                f.write("## 🌐 Enregistrements DNS\n\n")
                dns = self.results['dns_records']
                
                if dns.get('MX'):
                    f.write("### 📧 Enregistrements MX (Mail)\n\n")
                    for mx in dns['MX']:
                        f.write(f"- `{mx}`\n")
                    f.write("\n")
                
                if dns.get('NS'):
                    f.write("### 🌐 Enregistrements NS (Name Servers)\n\n")
                    for ns in dns['NS']:
                        f.write(f"- `{ns}`\n")
                    f.write("\n")
                
                if dns.get('TXT'):
                    f.write("### 📝 Enregistrements TXT (SPF, DMARC)\n\n")
                    f.write("<details>\n")
                    f.write("<summary>Voir les enregistrements TXT</summary>\n\n")
                    f.write("```\n")
                    for txt in dns['TXT']:
                        f.write(f"{txt}\n")
                    f.write("```\n")
                    f.write("</details>\n\n")
                
                if dns.get('IPv6'):
                    f.write("### 🌍 Support IPv6\n\n")
                    f.write("✅ **IPv6 activé**\n\n")
                    for ip in dns['IPv6']:
                        f.write(f"- `{ip}`\n")
                    f.write("\n")
            
            # 12. Sécurité avancée
            if 'security' in self.results:
                f.write("## 🔐 Analyse de sécurité\n\n")
                sec = self.results['security']
                
                f.write(f"### Score de sécurité: **{sec.get('grade', 'N/A')}** ({sec.get('percentage', 'N/A')})\n\n")
                f.write(f"**En-têtes de sécurité présents:** {sec.get('score', 'N/A')}\n\n")
                
                f.write("| En-tête | Statut | Valeur |\n")
                f.write("|---------|--------|--------|\n")
                
                for name, info in sec.get('headers', {}).items():
                    status = "✅" if info.get('present') else "❌"
                    value = info.get('value', 'Non configuré')[:50]
                    f.write(f"| **{name}** | {status} | `{value}` |\n")
                f.write("\n")
            
            # 13. Vulnérabilités
            if 'vulnerabilities' in self.results:
                f.write("## 🛡️ Vulnérabilités détectées\n\n")
                vuln = self.results['vulnerabilities']
                
                if vuln.get('exposed_files'):
                    f.write("### ⚠️ Fichiers sensibles exposés\n\n")
                    for file in vuln['exposed_files']:
                        f.write(f"- 🚨 `{file}`\n")
                    f.write("\n")
                
                if vuln.get('outdated_libraries'):
                    f.write("### 📚 Librairies obsolètes\n\n")
                    for lib in vuln['outdated_libraries']:
                        f.write(f"- ⚠️ {lib}\n")
                    f.write("\n")
                
                if vuln.get('directory_listing'):
                    f.write("### 📂 Directory Listing\n\n")
                    f.write("⚠️ **Directory listing activé** - Risque de sécurité\n\n")
            
            # 14. Performance
            if 'performance' in self.results:
                f.write("## ⚡ Performance\n\n")
                perf = self.results['performance']
                
                f.write("| Métrique | Valeur |\n")
                f.write("|----------|--------|\n")
                if 'response_time' in perf:
                    f.write(f"| **Temps de réponse** | {perf['response_time']} |\n")
                if 'page_size' in perf:
                    f.write(f"| **Taille de la page** | {perf['page_size']} |\n")
                if 'compression' in perf:
                    f.write(f"| **Compression** | {perf['compression']} |\n")
                if 'cache_control' in perf:
                    f.write(f"| **Cache-Control** | {perf['cache_control']} |\n")
                f.write("\n")
            
            # 15. SEO
            if 'seo' in self.results:
                f.write("## 📱 SEO & Compatibilité\n\n")
                seo = self.results['seo']
                
                responsive = "✅ Oui" if seo.get('responsive') else "❌ Non"
                f.write(f"- **Responsive:** {responsive}\n")
                
                robots = "✅ Présent" if seo.get('robots_txt') else "❌ Absent"
                f.write(f"- **robots.txt:** {robots}\n")
                
                sitemap = "✅ Présent" if seo.get('sitemap_xml') else "❌ Absent"
                f.write(f"- **sitemap.xml:** {sitemap}\n")
                
                if 'canonical' in seo:
                    f.write(f"- **Canonical URL:** `{seo['canonical']}`\n")
                
                if 'favicon' in seo:
                    f.write(f"- **Favicon:** ✅ Présent\n")
                
                f.write("\n")
                
                if seo.get('open_graph'):
                    f.write("### 📘 Open Graph (Facebook)\n\n")
                    f.write("✅ Tags Open Graph configurés\n\n")
                
                if seo.get('twitter_cards'):
                    f.write("### 🐦 Twitter Cards\n\n")
                    f.write("✅ Twitter Cards configurées\n\n")
            
            # 16. Contenu
            if 'content_analysis' in self.results:
                f.write("## 📄 Analyse de contenu\n\n")
                content = self.results['content_analysis']
                
                f.write("| Métrique | Valeur |\n")
                f.write("|----------|--------|\n")
                if 'images_count' in content:
                    f.write(f"| **Nombre d'images** | {content['images_count']} |\n")
                if 'images_without_alt' in content:
                    f.write(f"| **Images sans attribut alt** | ⚠️ {content['images_without_alt']} |\n")
                if 'internal_links' in content:
                    f.write(f"| **Liens internes** | {content['internal_links']} |\n")
                if 'external_links' in content:
                    f.write(f"| **Liens externes** | {content['external_links']} |\n")
                if 'text_to_html_ratio' in content:
                    f.write(f"| **Ratio texte/HTML** | {content['text_to_html_ratio']} |\n")
                if 'language' in content:
                    f.write(f"| **Langue** | {content['language']} |\n")
                f.write("\n")
                
                if content.get('headings'):
                    f.write("### 📋 Structure des titres\n\n")
                    for h, count in content['headings'].items():
                        f.write(f"- **{h.upper()}:** {count}\n")
                    f.write("\n")
            
            # 17. E-commerce
            if 'ecommerce' in self.results:
                f.write("## 💳 E-commerce\n\n")
                ec = self.results['ecommerce']
                
                if 'platform' in ec:
                    f.write(f"**Plateforme:** {ec['platform']}\n\n")
                
                if ec.get('payment_platforms'):
                    f.write("**Moyens de paiement détectés:**\n\n")
                    for platform in ec['payment_platforms']:
                        f.write(f"- 💳 {platform}\n")
                    f.write("\n")
            
            # 18. UX Features
            f.write("## 🎮 Fonctionnalités UX\n\n")
            
            if 'ux_features' in self.results:
                ux = self.results['ux_features']
                
                # Pop-ups
                if ux.get('popups_detected'):
                    f.write("- 🎭 **Pop-ups détectés:** Oui\n")
                else:
                    f.write("- 🎭 **Pop-ups détectés:** Non\n")
                
                # Lazy loading
                if ux.get('lazy_loading'):
                    f.write("- ⚡ **Lazy loading:** Activé\n")
                else:
                    f.write("- ⚡ **Lazy loading:** Non détecté\n")
                
                # Mode sombre
                if ux.get('dark_mode'):
                    f.write("- 🌙 **Mode sombre:** Disponible\n")
                else:
                    f.write("- 🌙 **Mode sombre:** Non détecté\n")
                
                # Accessibilité
                if ux.get('accessibility_features'):
                    f.write(f"- ♿ **Accessibilité:** {ux.get('aria_labels', 0)} labels ARIA\n")
                else:
                    f.write("- ♿ **Accessibilité:** Aucun label ARIA détecté\n")
                
                # GDPR
                if ux.get('gdpr_compliance'):
                    f.write("- 🍪 **Conformité GDPR:** ")
                    f.write(', '.join(ux['gdpr_compliance']) + "\n")
                else:
                    f.write("- 🍪 **Conformité GDPR:** Aucun outil détecté\n")
            else:
                f.write("*Aucune fonctionnalité UX détectée*\n")
            
            f.write("\n")
            
            # 19. Réseaux sociaux
            f.write("## 📱 Réseaux sociaux\n\n")
            
            if 'social_media' in self.results:
                social = self.results['social_media']
                
                if social.get('links'):
                    f.write("### 🔗 Profils sociaux détectés\n\n")
                    for platform, link in social['links'].items():
                        f.write(f"- **{platform.title()}:** {link}\n")
                    f.write("\n")
                else:
                    f.write("### 🔗 Profils sociaux\n\n")
                    f.write("*Aucun profil social détecté sur la page d'accueil*\n\n")
                
                if social.get('tracking_pixels'):
                    f.write("### 📊 Pixels de tracking détectés\n\n")
                    for pixel in social['tracking_pixels']:
                        f.write(f"- 📊 {pixel}\n")
                    f.write("\n")
                else:
                    f.write("### 📊 Pixels de tracking\n\n")
                    f.write("*Aucun pixel de tracking détecté*\n\n")
                
                if social.get('chat_support'):
                    f.write("### 💬 Chat / Support client\n\n")
                    for chat in social['chat_support']:
                        f.write(f"- 💬 {chat}\n")
                    f.write("\n")
                else:
                    f.write("### 💬 Chat / Support client\n\n")
                    f.write("*Aucun outil de chat détecté*\n\n")
            else:
                f.write("*Aucune donnée sur les réseaux sociaux*\n\n")
            
            # 20. Design
            f.write("## 🎨 Technologies de design\n\n")
            
            if 'design' in self.results:
                design = self.results['design']
                
                if design.get('css_frameworks'):
                    f.write("### 🎨 Frameworks CSS\n\n")
                    for fw in design['css_frameworks']:
                        f.write(f"- {fw}\n")
                    f.write("\n")
                else:
                    f.write("### 🎨 Frameworks CSS\n\n")
                    f.write("*Aucun framework CSS détecté*\n\n")
                
                if design.get('animation_libraries'):
                    f.write("### ✨ Librairies d'animation\n\n")
                    for lib in design['animation_libraries']:
                        f.write(f"- {lib}\n")
                    f.write("\n")
                else:
                    f.write("### ✨ Librairies d'animation\n\n")
                    f.write("*Aucune librairie d'animation détectée*\n\n")
                
                if design.get('font_sources'):
                    f.write("### 🔤 Sources de polices\n\n")
                    for font in design['font_sources']:
                        f.write(f"- {font}\n")
                    f.write("\n")
                else:
                    f.write("### 🔤 Sources de polices\n\n")
                    f.write("*Aucune source de police externe détectée*\n\n")
            else:
                f.write("*Aucune technologie de design détectée*\n\n")
            
            # 21. Backend Technologies
            if 'backend_technologies' in self.results:
                f.write("## ⚙️ Technologies Backend\n\n")
                backend = self.results['backend_technologies']
                
                if backend.get('http_version'):
                    f.write(f"- **Version HTTP:** {backend['http_version']}\n")
                
                if backend.get('apis'):
                    f.write(f"- **APIs détectées:** {', '.join(backend['apis'])}\n")
                
                if backend.get('websockets'):
                    f.write("- **WebSockets:** ✅ Détectés\n")
                
                if backend.get('service_worker'):
                    f.write("- **Service Worker:** ✅ Détecté (PWA possible)\n")
                
                if backend.get('pwa'):
                    f.write(f"- **PWA:** {backend['pwa']}\n")
                
                if backend.get('webassembly'):
                    f.write("- **WebAssembly:** ✅ Détecté\n")
                
                f.write("\n")
            
            # 22. Multi-langue
            if 'multilingual' in self.results:
                f.write("## 🌐 Support Multi-langue\n\n")
                ml = self.results['multilingual']
                
                if ml.get('multilingual'):
                    f.write("✅ **Site multilingue détecté**\n\n")
                    if ml.get('languages'):
                        f.write("**Langues disponibles:**\n\n")
                        for lang in ml['languages']:
                            f.write(f"- {lang}\n")
                        f.write("\n")
                else:
                    f.write("*Support multi-langue non détecté*\n\n")
            
            # 23. Pages légales
            if 'legal_compliance' in self.results:
                f.write("## 📜 Conformité Légale\n\n")
                legal = self.results['legal_compliance']
                
                if legal.get('pages_found'):
                    f.write("**Pages légales détectées:**\n\n")
                    for page in legal['pages_found']:
                        f.write(f"- ✅ {page}\n")
                    f.write("\n")
                else:
                    f.write("*Aucune page légale détectée*\n\n")
            
            # 24. Emails exposés
            if 'exposed_emails' in self.results:
                f.write("## 📧 Emails Exposés\n\n")
                f.write("⚠️ **Emails trouvés dans le code source:**\n\n")
                for email in self.results['exposed_emails']:
                    f.write(f"- `{email}`\n")
                f.write("\n")
                f.write("*Note: Ces emails sont publiquement accessibles et peuvent être ciblés par des spammeurs.*\n\n")
            
            # 25. Médias
            if 'media' in self.results:
                f.write("## 📺 Médias\n\n")
                media = self.results['media']
                
                if media.get('videos'):
                    f.write("### 🎥 Vidéos\n\n")
                    for video in media['videos']:
                        f.write(f"- {video}\n")
                    f.write("\n")
                
                if media.get('pdf_count'):
                    f.write(f"### 📄 PDFs\n\n")
                    f.write(f"- **Nombre de PDFs liés:** {media['pdf_count']}\n\n")
                
                if media.get('audio_players'):
                    f.write(f"### 🔊 Audio\n\n")
                    f.write(f"- **Lecteurs audio:** {media['audio_players']}\n\n")
            
            # 26. Trust Indicators
            if 'trust_indicators' in self.results:
                f.write("## 🌟 Indicateurs de Confiance\n\n")
                trust = self.results['trust_indicators']
                
                if trust.get('trust_badges'):
                    f.write("**Badges de confiance détectés:**\n\n")
                    for badge in trust['trust_badges']:
                        f.write(f"- ⭐ {badge}\n")
                    f.write("\n")
                else:
                    f.write("*Aucun badge de confiance détecté*\n\n")
            
            # Footer
            f.write("---\n\n")
            f.write("*Rapport généré automatiquement par Web Scanner Pro*\n")
            f.write(f"*Date: {self.results.get('scan_date', 'N/A')}*\n\n")
            f.write("**© 2025 Abdel ATIA - Tous droits réservés**\n")
        
        print(f"📄 Résultats Markdown sauvegardés dans: {filename}")


def main():
    # URL du site à scanner
    url = "https://hrs-solutions.com/"
    
    # Créer le scanner
    scanner = WebScanner(url)
    
    # Lancer le scan
    results = scanner.scan()
    
    # Afficher les résultats
    scanner.print_results()
    
    # Sauvegarder les résultats en JSON et Markdown
    scanner.save_results()
    scanner.save_results_markdown()


if __name__ == "__main__":
    main()

