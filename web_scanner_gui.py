#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Web Scanner GUI - Interface graphique pour le scanner de sites web
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import sys
import io
from web_scanner import WebScanner

class TextRedirector:
    """Redirige la sortie vers le widget de texte"""
    def __init__(self, widget):
        self.widget = widget
        
    def write(self, text):
        self.widget.insert(tk.END, text)
        self.widget.see(tk.END)
        self.widget.update_idletasks()
    
    def flush(self):
        pass

class WebScannerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🔍 Web Scanner Pro - Analyseur de Site Web")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Variables
        self.url_var = tk.StringVar(value="https://hrs-solutions.com/")
        self.is_scanning = False
        
        # Configuration de la couleur de fond
        self.root.configure(bg='#1e1e1e')
        
        self.create_widgets()
        
    def create_widgets(self):
        """Crée tous les widgets de l'interface"""
        
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configuration du redimensionnement
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # ===== EN-TÊTE =====
        header_frame = ttk.Frame(main_frame)
        header_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        header_frame.columnconfigure(0, weight=1)
        
        title_label = ttk.Label(
            header_frame, 
            text="🔍 Web Scanner Pro",
            font=('Arial', 24, 'bold'),
            foreground='#4CAF50'
        )
        title_label.grid(row=0, column=0)
        
        subtitle_label = ttk.Label(
            header_frame,
            text="Analyseur complet de sites web",
            font=('Arial', 10),
            foreground='#888'
        )
        subtitle_label.grid(row=1, column=0)
        
        # ===== ZONE DE SAISIE =====
        input_frame = ttk.LabelFrame(main_frame, text=" 🌐 URL du site à scanner ", padding="10")
        input_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        input_frame.columnconfigure(1, weight=1)
        
        # Label URL
        url_label = ttk.Label(input_frame, text="URL :", font=('Arial', 10, 'bold'))
        url_label.grid(row=0, column=0, padx=(0, 10), sticky=tk.W)
        
        # Champ de saisie URL
        self.url_entry = ttk.Entry(
            input_frame, 
            textvariable=self.url_var,
            font=('Arial', 11),
            width=50
        )
        self.url_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        
        # Bouton Scanner
        self.scan_button = ttk.Button(
            input_frame,
            text="🚀 Scanner",
            command=self.start_scan,
            width=15
        )
        self.scan_button.grid(row=0, column=2, padx=(0, 5))
        
        # Bouton Arrêter
        self.stop_button = ttk.Button(
            input_frame,
            text="⏹️ Arrêter",
            command=self.stop_scan,
            width=15,
            state=tk.DISABLED
        )
        self.stop_button.grid(row=0, column=3, padx=(0, 5))
        
        # Bouton Effacer
        clear_button = ttk.Button(
            input_frame,
            text="🗑️ Effacer",
            command=self.clear_output,
            width=15
        )
        clear_button.grid(row=0, column=4)
        
        # ===== ZONE DE SORTIE (Terminal) =====
        output_frame = ttk.LabelFrame(main_frame, text=" 📊 Résultats du scan ", padding="5")
        output_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
        # Zone de texte avec défilement (style terminal)
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            wrap=tk.WORD,
            font=('Consolas', 10),
            bg='#1e1e1e',
            fg='#00ff00',
            insertbackground='#00ff00',
            relief=tk.FLAT,
            padx=10,
            pady=10
        )
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # ===== BARRE D'ÉTAT =====
        status_frame = ttk.Frame(main_frame)
        status_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        status_frame.columnconfigure(0, weight=1)
        
        self.status_label = ttk.Label(
            status_frame,
            text="✅ Prêt à scanner",
            font=('Arial', 9),
            foreground='#4CAF50'
        )
        self.status_label.grid(row=0, column=0, sticky=tk.W)
        
        # Copyright
        copyright_label = ttk.Label(
            status_frame,
            text="© 2025 Abdel ATIA - Tous droits réservés",
            font=('Arial', 8),
            foreground='#888'
        )
        copyright_label.grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        
        # Barre de progression
        self.progress = ttk.Progressbar(
            status_frame,
            mode='indeterminate',
            length=200
        )
        self.progress.grid(row=0, column=1, padx=10)
        
        # Boutons d'action
        action_frame = ttk.Frame(status_frame)
        action_frame.grid(row=0, column=2, sticky=tk.E)
        
        save_json_button = ttk.Button(
            action_frame,
            text="💾 Sauvegarder JSON",
            command=self.save_json,
            width=18
        )
        save_json_button.grid(row=0, column=0, padx=5)
        
        save_md_button = ttk.Button(
            action_frame,
            text="📄 Sauvegarder MD",
            command=self.save_markdown,
            width=18
        )
        save_md_button.grid(row=0, column=1, padx=5)
        
        # Message de bienvenue
        self.print_welcome()
        
    def print_welcome(self):
        """Affiche le message de bienvenue"""
        welcome_msg = """
╔══════════════════════════════════════════════════════════════════════════╗
║                    🔍 WEB SCANNER PRO - VERSION 2.0                      ║
║                      © 2025 Abdel ATIA                                   ║
╚══════════════════════════════════════════════════════════════════════════╝

Bienvenue dans Web Scanner Pro !

📋 Fonctionnalités :
  • 👤 Informations WHOIS et propriétaire du domaine
  • 🔐 Analyse de sécurité complète (score A+ à D)
  • 🛡️ Détection de vulnérabilités
  • ⚡ Analyse de performance
  • 💻 Détection de technologies (CMS, frameworks, etc.)
  • 🌐 Enregistrements DNS complets
  • 📱 SEO et compatibilité
  • 💳 E-commerce et paiement
  • 📊 Analytics et réseaux sociaux
  • ... et bien plus encore !

📝 Instructions :
  1. Entrez l'URL du site à scanner
  2. Cliquez sur "🚀 Scanner"
  3. Les résultats s'afficheront en temps réel
  4. Sauvegardez en JSON ou Markdown

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

"""
        self.output_text.insert(tk.END, welcome_msg)
        self.output_text.tag_config('welcome', foreground='#00ff00')
        
    def clear_output(self):
        """Efface la zone de sortie"""
        self.output_text.delete(1.0, tk.END)
        self.print_welcome()
        self.status_label.config(text="✅ Prêt à scanner", foreground='#4CAF50')
        
    def start_scan(self):
        """Démarre le scan dans un thread séparé"""
        url = self.url_var.get().strip()
        
        if not url:
            messagebox.showwarning("URL manquante", "Veuillez entrer une URL à scanner")
            return
        
        if not url.startswith('http'):
            url = 'https://' + url
            self.url_var.set(url)
        
        # Désactiver les boutons
        self.scan_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.url_entry.config(state=tk.DISABLED)
        
        # Effacer la sortie précédente
        self.output_text.delete(1.0, tk.END)
        
        # Démarrer la barre de progression
        self.progress.start(10)
        self.status_label.config(text="🔄 Scan en cours...", foreground='#FFA500')
        
        self.is_scanning = True
        
        # Démarrer le scan dans un thread
        scan_thread = threading.Thread(target=self.run_scan, args=(url,), daemon=True)
        scan_thread.start()
        
    def run_scan(self, url):
        """Exécute le scan"""
        try:
            # Rediriger stdout vers le widget de texte
            old_stdout = sys.stdout
            old_stderr = sys.stderr
            sys.stdout = TextRedirector(self.output_text)
            sys.stderr = TextRedirector(self.output_text)
            
            # Créer et lancer le scanner
            self.scanner = WebScanner(url)
            self.results = self.scanner.scan()
            
            # Afficher un résumé
            print("\n" + "="*60)
            print("✅ SCAN TERMINÉ AVEC SUCCÈS !")
            print("="*60)
            
            self.scanner.print_results()
            
            print("\n💡 Utilisez les boutons en bas pour sauvegarder les résultats.")
            
            # Restaurer stdout
            sys.stdout = old_stdout
            sys.stderr = old_stderr
            
            # Mettre à jour l'interface
            self.root.after(0, self.scan_complete)
            
        except Exception as e:
            # Restaurer stdout
            sys.stdout = old_stdout
            sys.stderr = old_stderr
            
            error_msg = f"\n❌ ERREUR lors du scan:\n{str(e)}\n"
            self.output_text.insert(tk.END, error_msg)
            self.root.after(0, self.scan_error, str(e))
    
    def scan_complete(self):
        """Appelé quand le scan est terminé"""
        self.scan_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.url_entry.config(state=tk.NORMAL)
        self.progress.stop()
        self.status_label.config(text="✅ Scan terminé avec succès !", foreground='#4CAF50')
        self.is_scanning = False
        
    def scan_error(self, error):
        """Appelé en cas d'erreur"""
        self.scan_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.url_entry.config(state=tk.NORMAL)
        self.progress.stop()
        self.status_label.config(text=f"❌ Erreur: {error[:50]}...", foreground='#FF0000')
        self.is_scanning = False
        
    def stop_scan(self):
        """Arrête le scan (simulation)"""
        if self.is_scanning:
            self.is_scanning = False
            self.scan_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.url_entry.config(state=tk.NORMAL)
            self.progress.stop()
            self.status_label.config(text="⏹️ Scan arrêté", foreground='#FFA500')
            self.output_text.insert(tk.END, "\n\n⏹️ Scan interrompu par l'utilisateur.\n")
    
    def save_json(self):
        """Sauvegarde les résultats en JSON"""
        if not hasattr(self, 'scanner'):
            messagebox.showwarning("Aucun résultat", "Veuillez d'abord effectuer un scan")
            return
        
        try:
            self.scanner.save_results('scan_results.json')
            messagebox.showinfo("Succès", "Résultats sauvegardés dans scan_results.json")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de la sauvegarde: {str(e)}")
    
    def save_markdown(self):
        """Sauvegarde les résultats en Markdown"""
        if not hasattr(self, 'scanner'):
            messagebox.showwarning("Aucun résultat", "Veuillez d'abord effectuer un scan")
            return
        
        try:
            self.scanner.save_results_markdown('scan_results.md')
            messagebox.showinfo("Succès", "Rapport sauvegardé dans scan_results.md")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de la sauvegarde: {str(e)}")

def main():
    """Lance l'interface graphique"""
    root = tk.Tk()
    app = WebScannerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()

