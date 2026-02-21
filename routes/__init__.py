from .admin import admin_bp
from .main import main_bp
from .researcher import researcher_bp
from .search import search_bp
from .tree import tree_bp

__all__ = ["main_bp", "researcher_bp", "tree_bp", "search_bp", "admin_bp"]
