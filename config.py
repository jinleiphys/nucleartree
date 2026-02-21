import os

basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{os.path.join(basedir, 'nuclear_tree.db')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # API settings
    INSPIRE_API_BASE = "https://inspirehep.net/api"
    ARXIV_CATEGORIES = ["nucl-th", "nucl-ex"]

    # Pagination
    RESULTS_PER_PAGE = 20
