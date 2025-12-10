import pytest
import sys
from pathlib import Path

# Ajouter tous les dossiers sources au PYTHONPATH
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / 'Python-4-Dod'))
# sys.path.insert(0, str(project_root / 'src1'))
# sys.path.insert(0, str(project_root / 'src2'))

# Fixtures communes à tous les modules
@pytest.fixture
def sample_user():
    return {
        'id': 1,
        'name': 'Test User',
        'email': 'test@example.com'
    }

@pytest.fixture
def db_connection_src():
    """Connexion DB pour src/"""
    from database.connection import get_database
    db = get_database()
    yield db
    # Cleanup si nécessaire

@pytest.fixture
def db_connection_src1():
    """Connexion DB pour src1/"""
    from src1.database.connection import get_database as get_db1
    db = get_db1()
    yield db