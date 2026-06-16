# Branch di default per i nuovi repository
git config --global init.defaultBranch main

# Editor per i messaggi di commit (VS Code in attesa)
git config --global core.editor "code --wait"

# Strategia per git pull: rebase (storia lineare) o merge
git config --global pull.rebase false
