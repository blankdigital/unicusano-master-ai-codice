# Rimuovi il file dallo staging del commit più recente, mantienilo sul disco
git reset --soft HEAD~1
git restore --staged .env
echo ".env" >> .gitignore
git add .gitignore
git commit -m "Aggiungi .env a gitignore"
