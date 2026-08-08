import os
import csv
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class GestionStockApp(tk.Tk):
    def __init__(self):
        super().__init__()
        
        # 1. PARAMÈTRES GÉNÉRAUX DE LA FENÊTRE
        self.title("Mini Gestion de Stock")
        
        # Définition de la taille de la fenêtre
        self.largeur_fenetre = 650
        self.hauteur_fenetre = 550
        
        # Centrage automatique de la fenêtre à l'écran
        self._centrer_fenetre()
        
        # Fichier CSV utilisé pour sauvegarder les données
        self.csv_file = "produits.csv"
        
        # 2. VARIABLES DE SAISIE (LIÉES AUX CHAMPS DU FORMULAIRE)
        self.nom_var = tk.StringVar()
        self.prix_var = tk.StringVar()
        self.qty_var = tk.StringVar()
        
        # Variable interne pour retenir l'ID (iid) de la ligne sélectionnée dans le tableau
        self.ligne_selectionnee_iid = None
        
        # 3. CRÉATION DES COMPOSANTS GRAPHIQUES (UI)
        self._creer_interface()
        
        # 4. CHARGEMENT INITIAL DES DONNÉES
        self._charger_depuis_csv()
        
        # Liaison de la désélection quand on clique dans le vide du tableau
        self.tree.bind("<Escape>", lambda event: self._reinitialiser_formulaire())

    def _centrer_fenetre(self):
        """
        Calcule les coordonnées x et y pour afficher la fenêtre
        pile au milieu de l'écran de l'utilisateur.
        """
        largeur_ecran = self.winfo_screenwidth()
        hauteur_ecran = self.winfo_screenheight()
        
        x = (largeur_ecran // 2) - (self.largeur_fenetre // 2)
        y = (hauteur_ecran // 2) - (self.hauteur_fenetre // 2)
        
        # Positionnement de la fenêtre
        self.geometry(f"{self.largeur_fenetre}x{self.hauteur_fenetre}+{x}+{y}")

    def _creer_interface(self):
        """
        Crée la structure graphique de l'application :
        - Un titre principal en haut.
        - Un formulaire de saisie au milieu.
        - Les boutons d'action (Ajouter, Modifier, Supprimer).
        - Un tableau Treeview avec sa barre de défilement (Scrollbar).
        """
        # Palette de couleurs discrètes et modernes
        bg_color = "#F3F4F6"      # Gris clair pour le fond global
        card_color = "#FFFFFF"    # Blanc pour les cadres de formulaire
        text_color = "#1F2937"    # Anthracite pour le texte
        primary_blue = "#2563EB"  # Bleu pour le titre
        
        self.configure(bg=bg_color)
        
        # Style ttk personnalisé pour moderniser les widgets
        style = ttk.Style()
        style.theme_use("clam")
        
        # Style pour le Treeview
        style.configure("Treeview", 
                        background=card_color, 
                        foreground=text_color, 
                        rowheight=25, 
                        fieldbackground=card_color,
                        font=("Segoe UI", 10))
        style.configure("Treeview.Heading", 
                        background="#E5E7EB", 
                        foreground=text_color, 
                        font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", primary_blue)], foreground=[("selected", "#FFFFFF")])

        # En-tête principal de la fenêtre
        header_lbl = tk.Label(
            self, 
            text="📦 Mini Gestion de Stock", 
            font=("Segoe UI", 18, "bold"), 
            fg=primary_blue, 
            bg=bg_color
        )
        header_lbl.pack(pady=(15, 10))

        # --- ZONE 1 : FORMULAIRE DE SAISIE ---
        # Cadre blanc pour regrouper le formulaire (effet "carte")
        form_frame = tk.LabelFrame(
            self, 
            text=" Saisie du Produit ", 
            font=("Segoe UI", 10, "bold"),
            fg=text_color,
            bg=card_color, 
            padx=15, 
            pady=15, 
            bd=1, 
            relief="solid"
        )
        form_frame.pack(fill="x", padx=20, pady=10)
        
        # Configuration des colonnes du formulaire pour l'alignement
        form_frame.columnconfigure(1, weight=1)
        
        # Champ de saisie : Nom du produit
        lbl_nom = tk.Label(form_frame, text="Nom du produit :", font=("Segoe UI", 10), bg=card_color, fg=text_color)
        lbl_nom.grid(row=0, column=0, sticky="w", pady=5)
        self.entry_nom = ttk.Entry(form_frame, textvariable=self.nom_var, font=("Segoe UI", 10))
        self.entry_nom.grid(row=0, column=1, sticky="ew", padx=(10, 0), pady=5)
        self.entry_nom.focus() # Place le curseur directement ici au démarrage
        
        # Champ de saisie : Prix
        lbl_prix = tk.Label(form_frame, text="Prix (€) :", font=("Segoe UI", 10), bg=card_color, fg=text_color)
        lbl_prix.grid(row=1, column=0, sticky="w", pady=5)
        self.entry_prix = ttk.Entry(form_frame, textvariable=self.prix_var, font=("Segoe UI", 10))
        self.entry_prix.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=5)
        
        # Champ de saisie : Quantité
        lbl_qty = tk.Label(form_frame, text="Quantité :", font=("Segoe UI", 10), bg=card_color, fg=text_color)
        lbl_qty.grid(row=2, column=0, sticky="w", pady=5)
        self.entry_qty = ttk.Entry(form_frame, textvariable=self.qty_var, font=("Segoe UI", 10))
        self.entry_qty.grid(row=2, column=1, sticky="ew", padx=(10, 0), pady=5)

        # --- ZONE 2 : BOUTONS D'ACTION ---
        btn_frame = tk.Frame(self, bg=bg_color)
        btn_frame.pack(fill="x", padx=20, pady=5)
        
        # Bouton Ajouter (Vert/Bleu moderne)
        self.btn_ajouter = tk.Button(
            btn_frame, 
            text="➕ Ajouter", 
            font=("Segoe UI", 10, "bold"), 
            bg="#10B981", 
            fg="white", 
            activebackground="#059669", 
            activeforeground="white",
            relief="flat", 
            padx=15, 
            pady=5, 
            cursor="hand2",
            command=self._on_ajouter
        )
        self.btn_ajouter.pack(side="left", padx=(0, 10))
        
        # Bouton Modifier (Bleu royal)
        self.btn_modifier = tk.Button(
            btn_frame, 
            text="✏️ Modifier", 
            font=("Segoe UI", 10, "bold"), 
            bg="#3B82F6", 
            fg="white", 
            activebackground="#2563EB", 
            activeforeground="white",
            relief="flat", 
            padx=15, 
            pady=5, 
            cursor="hand2",
            command=self._on_modifier
        )
        self.btn_modifier.pack(side="left", padx=10)
        
        # Bouton Supprimer (Rouge danger)
        self.btn_supprimer = tk.Button(
            btn_frame, 
            text="🗑️ Supprimer", 
            font=("Segoe UI", 10, "bold"), 
            bg="#EF4444", 
            fg="white", 
            activebackground="#DC2626", 
            activeforeground="white",
            relief="flat", 
            padx=15, 
            pady=5, 
            cursor="hand2",
            command=self._on_supprimer
        )
        self.btn_supprimer.pack(side="left", padx=10)
        
        # Bouton Vider (Gris neutre pour réinitialiser le formulaire)
        self.btn_clear = tk.Button(
            btn_frame,
            text="Clear",
            font=("Segoe UI", 10),
            bg="#9CA3AF",
            fg="white",
            activebackground="#767C85",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            cursor="hand2",
            command=self._reinitialiser_formulaire
        )
        self.btn_clear.pack(side="right")

        # --- ZONE 3 : TABLEAU D'AFFICHAGE DES PRODUITS ---
        # Cadre conteneur pour le tableau et la scrollbar
        table_frame = tk.Frame(self, bg=bg_color)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(15, 20))
        
        # Définition des colonnes du tableau
        colonnes = ("nom", "prix", "quantite")
        self.tree = ttk.Treeview(table_frame, columns=colonnes, show="headings", selectmode="browse")
        
        # Titres des en-têtes et tailles
        self.tree.heading("nom", text="Nom du Produit", anchor="w")
        self.tree.heading("prix", text="Prix unitaire (€)", anchor="e")
        self.tree.heading("quantite", text="Quantité en Stock", anchor="e")
        
        self.tree.column("nom", width=250, minwidth=150, stretch=True)
        self.tree.column("prix", width=120, minwidth=80, anchor="e", stretch=False)
        self.tree.column("quantite", width=120, minwidth=80, anchor="e", stretch=False)
        
        # Ajout de la barre de défilement verticale (Scrollbar)
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Positionnement des widgets du tableau
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Événement de sélection : remplit les champs de saisie dès qu'on clique sur une ligne
        self.tree.bind("<<TreeviewSelect>>", self._on_ligne_selectionnee)

    # ==========================================
    # LOGIQUE D'ENREGISTREMENT ET FICHIER CSV
    # ==========================================
    def _charger_depuis_csv(self):
        """
        Lit le fichier 'produits.csv' s'il existe et charge son contenu
        dans le Treeview graphique de l'application.
        Si le fichier n'existe pas, il le crée avec une ligne d'en-tête.
        """
        # Nettoyer le tableau avant d'y injecter les données
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        if not os.path.exists(self.csv_file):
            # Créer le fichier avec les en-têtes s'il n'existe pas
            try:
                with open(self.csv_file, mode="w", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f, delimiter=";")
                    writer.writerow(["Nom", "Prix", "Quantite"])
            except Exception as e:
                messagebox.showerror("Erreur de fichier", f"Impossible de créer le fichier de sauvegarde :\n{e}")
            return
            
        # Lire le fichier CSV existant
        try:
            with open(self.csv_file, mode="r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f, delimiter=";")
                en_tetes = next(reader, None) # Ignorer la première ligne d'en-tête
                
                for index, ligne in enumerate(reader):
                    if len(ligne) >= 3:
                        nom = ligne[0]
                        prix = ligne[1]
                        qty = ligne[2]
                        # Insérer dans le Treeview graphique
                        self.tree.insert("", "end", iid=index, values=(nom, prix, qty))
        except Exception as e:
            messagebox.showerror("Erreur de chargement", f"Erreur lors de la lecture du fichier CSV :\n{e}")

    def _sauvegarder_dans_csv(self):
        """
        Parcourt l'ensemble des éléments affichés dans le Treeview
        et les réécrit dans 'produits.csv' pour sauvegarder l'état.
        """
        try:
            with open(self.csv_file, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f, delimiter=";")
                # Écrire l'en-tête d'abord
                writer.writerow(["Nom", "Prix", "Quantite"])
                
                # Écrire chaque ligne présente dans le tableau graphique
                for iid in self.tree.get_children():
                    valeurs = self.tree.item(iid, "values")
                    writer.writerow(valeurs)
        except Exception as e:
            messagebox.showerror("Erreur de sauvegarde", f"Impossible de sauvegarder dans le fichier CSV :\n{e}")

    # ==========================================
    # INTERACTIONS UTILISATEUR & CRUD
    # ==========================================
    def _valider_saisie(self):
        """
        Vérifie la validité des informations saisies dans les champs.
        Retourne (True, nom, prix, quantite) si valide, sinon (False, None, None, None)
        """
        nom = self.nom_var.get().strip()
        prix_str = self.prix_var.get().strip()
        qty_str = self.qty_var.get().strip()
        
        # Validation 1 : Vérifier que les champs ne sont pas vides
        if not nom or not prix_str or not qty_str:
            messagebox.showwarning("Saisie incomplète", "Veuillez remplir tous les champs du formulaire.")
            return False, None, None, None
            
        # Validation 2 : Le prix doit être un nombre décimal positif
        try:
            prix = float(prix_str.replace(",", ".")) # Accepte la virgule ou le point
            if prix < 0:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Valeur incorrecte", "Le prix doit être un nombre positif (ex: 12.50).")
            return False, None, None, None
            
        # Validation 3 : La quantité doit être un entier positif
        try:
            qty = int(qty_str)
            if qty < 0:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Valeur incorrecte", "La quantité doit être un nombre entier positif (ex: 5).")
            return False, None, None, None
            
        return True, nom, f"{prix:.2f}", str(qty)

    def _on_ajouter(self):
        """
        Ajoute un nouveau produit dans le Treeview et le fichier CSV.
        """
        est_valide, nom, prix, qty = self._valider_saisie()
        if not est_valide:
            return
            
        # Générer un nouvel IID unique basé sur le nombre de lignes actuelles
        nouvel_iid = len(self.tree.get_children())
        # S'assurer que l'IID n'existe pas déjà (en boucle si besoin)
        while self.tree.exists(nouvel_iid):
            nouvel_iid += 1
            
        # Insérer graphiquement dans la liste
        self.tree.insert("", "end", iid=nouvel_iid, values=(nom, prix, qty))
        
        # Mettre à jour la sauvegarde locale
        self._sauvegarder_dans_csv()
        
        # Réinitialiser les champs et notifier l'utilisateur
        self._reinitialiser_formulaire()
        messagebox.showinfo("Succès", f"Le produit '{nom}' a été ajouté avec succès.")

    def _on_modifier(self):
        """
        Met à jour le produit sélectionné dans le tableau et sauvegarde les modifications.
        """
        # Vérifier si une ligne est sélectionnée
        if self.ligne_selectionnee_iid is None:
            messagebox.showwarning("Sélection requise", "Veuillez sélectionner un produit dans le tableau pour le modifier.")
            return
            
        est_valide, nom, prix, qty = self._valider_saisie()
        if not est_valide:
            return
            
        # Mettre à jour les valeurs de la ligne sélectionnée dans le Treeview
        self.tree.item(self.ligne_selectionnee_iid, values=(nom, prix, qty))
        
        # Mettre à jour la sauvegarde locale
        self._sauvegarder_dans_csv()
        
        # Réinitialiser le formulaire
        self._reinitialiser_formulaire()
        messagebox.showinfo("Succès", f"Le produit '{nom}' a été modifié avec succès.")

    def _on_supprimer(self):
        """
        Supprime le produit sélectionné après confirmation et actualise le fichier CSV.
        """
        # Vérifier si une ligne est sélectionnée
        if self.ligne_selectionnee_iid is None:
            messagebox.showwarning("Sélection requise", "Veuillez sélectionner un produit dans le tableau pour le supprimer.")
            return
            
        nom_produit = self.nom_var.get()
        
        # Demander une confirmation
        confirmation = messagebox.askyesno(
            "Confirmation de suppression", 
            f"Êtes-vous sûr de vouloir supprimer le produit '{nom_produit}' ?"
        )
        
        if confirmation:
            # Supprimer la ligne graphiquement
            self.tree.delete(self.ligne_selectionnee_iid)
            
            # Sauvegarder l'état actuel (sans la ligne supprimée)
            self._sauvegarder_dans_csv()
            
            # Réinitialiser le formulaire
            self._reinitialiser_formulaire()
            messagebox.showinfo("Succès", f"Le produit '{nom_produit}' a été supprimé.")

    def _on_ligne_selectionnee(self, event):
        """
        Se déclenche dès que l'utilisateur sélectionne un produit dans le tableau.
        Remplit automatiquement les champs du formulaire avec les valeurs existantes
        pour faciliter la modification ou la suppression.
        """
        selection = self.tree.selection()
        if selection:
            # Récupérer l'IID de la ligne cliquée
            self.ligne_selectionnee_iid = selection[0]
            
            # Récupérer les valeurs de la ligne (Nom, Prix, Quantité)
            valeurs = self.tree.item(self.ligne_selectionnee_iid, "values")
            
            # Mettre à jour les variables pour remplir le formulaire
            self.nom_var.set(valeurs[0])
            self.prix_var.set(valeurs[1])
            self.qty_var.set(valeurs[2])
            
            # Désactiver le bouton d'ajout pendant qu'on manipule une sélection
            self.btn_ajouter.config(state="disabled")

    def _reinitialiser_formulaire(self):
        """
        Efface les champs de saisie, désélectionne les lignes du tableau 
        et réactive les fonctionnalités par défaut.
        """
        self.nom_var.set("")
        self.prix_var.set("")
        self.qty_var.set("")
        self.ligne_selectionnee_iid = None
        
        # Vider la sélection graphique dans le Treeview
        self.tree.selection_remove(self.tree.selection())
        
        # Réactiver le bouton d'ajout
        self.btn_ajouter.config(state="normal")
        self.entry_nom.focus()

# Point d'entrée de l'application
if __name__ == "__main__":
    app = GestionStockApp()
    app.mainloop()