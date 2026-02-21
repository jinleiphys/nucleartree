"""Main page routes (home, about)."""

import random

from flask import Blueprint, render_template

from models import Relationship, Researcher, db

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    total_researchers = Researcher.query.count()
    total_relationships = Relationship.query.count()
    institutions = db.session.query(
        db.func.count(db.distinct(Researcher.current_institution))
    ).scalar() or 0

    # Featured researchers: those who have students
    featured = (
        Researcher.query
        .join(Relationship, Researcher.id == Relationship.advisor_id)
        .group_by(Researcher.id)
        .order_by(db.func.count(Relationship.id).desc())
        .limit(6)
        .all()
    )

    # Recent additions
    recent = Researcher.query.order_by(Researcher.created_at.desc()).limit(5).all()

    return render_template(
        "index.html",
        total_researchers=total_researchers,
        total_relationships=total_relationships,
        total_institutions=institutions,
        featured=featured,
        recent=recent,
    )


@main_bp.route("/about")
def about():
    return render_template("about.html")


@main_bp.route("/random")
def random_researcher():
    """Redirect to a random researcher profile."""
    from flask import redirect, url_for

    count = Researcher.query.count()
    if count == 0:
        return redirect(url_for("main.index"))
    offset = random.randint(0, count - 1)
    researcher = Researcher.query.offset(offset).first()
    return redirect(url_for("researcher.profile", researcher_id=researcher.id))
