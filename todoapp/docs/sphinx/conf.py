# Sphinx configuration for Todo FastAPI Project
# Genera documentazione automatica come Javadoc

import os
import sys

# Aggiungi il percorso del progetto per importare i moduli
# Da: todoapp/docs/sphinx
# A:  todoapp/ (root del package)
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

# Aggiungi todoapp/ al path Python
sys.path.insert(0, root_dir)

# Imposta variabili d'ambiente per evitare errori di import
os.environ.setdefault('DATABASE_URL', 'postgresql://postgres:1234@localhost:5432/todoapp_dev')
os.environ.setdefault('JWT_SECRET_KEY', 'verylongsecretkeyforhs512algorithmthatmustbeatleast32byteslong')
os.environ.setdefault('JWT_ALGORITHM', 'HS384')

# Debug: stampa i percorsi
print(f"Sphinx root path: {root_dir}")

# ─── Project Information ───
project = 'Todo FastAPI Service'
copyright = '2026, Todo Team'
author = 'Todo Team'
release = '1.0.0'
version = '1.0'

# ─── Extensions ───
extensions = [
    'sphinx.ext.autodoc',      # Documentazione automatica da docstring
    'sphinx.ext.napoleon',     # Supporto Google/NumPy docstring
    'sphinx.ext.viewcode',     # Link al codice sorgente
]

# Mock per moduli problematici (Python 3.13 compatibility)
autodoc_mock_imports = [
    'fastapi',
    'pydantic',
    'sqlalchemy',
    'jose',
    'passlib',
    'bcrypt',
]

# ─── Templates ───
templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# ─── HTML Theme ───
html_theme = 'sphinx_rtd_theme'

# ─── Autodoc Options ───
autodoc_default_options = {
    'members': True,           # Documenta tutti i membri
    'member-order': 'bysource', # Ordina per ordine nel sorgente
    'special-members': '__init__',
    'undoc-members': False,      # Solo membri con docstring
    'exclude-members': '__weakref__',
    'show-inheritance': True,  # Mostra ereditarietà
}

autodoc_typehints = 'description'  # Type hints nella descrizione
autodoc_typehints_description_target = 'documented'

# ─── Napoleon Options (Google-style docstrings) ───
napoleon_google_docstring = True
napoleon_numpy_docstring = False
napoleon_include_init_with_doc = True
napoleon_include_private_with_doc = False
napoleon_include_special_with_doc = True

# ─── Master Document ───
master_doc = 'index'
