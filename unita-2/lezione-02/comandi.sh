#!/usr/bin/env bash
# Comandi rapidi dalla dispensa - Lezione 2 U2

# Comando 1
git config --global user.name "Nome Cognome"
git config --global user.email "email@esempio.com"

# Comando 2
git checkout -b feature/nuova-automazione   # Crea e passa a un nuovo branch
# ... lavora, committa ...
git checkout main                            # Torna al branch principale
git merge feature/nuova-automazione          # Integra le modifiche

# Comando 3
git commit --amend -m "Nuovo messaggio corretto"

# Comando 4
git add file_risolto.py
git commit  # oppure: git merge --continue

