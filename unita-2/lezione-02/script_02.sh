# Generare la chiave (premere Invio per accettare i default)
ssh-keygen -t ed25519 -C "email@esempio.com"

# Mostrare la chiave pubblica da incollare in GitHub → Settings → SSH Keys
cat ~/.ssh/id_ed25519.pub
