# Verifichiamo insieme l'environment (installato in Unità 2)
python --version  # 3.11+
git --version
docker --version

# Clone repo Unità 3
git clone <URL_REPO_AGENTS>
cd master-ai-agents

# Virtual environment
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
