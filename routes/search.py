"""Search routes."""

from flask import Blueprint, jsonify, render_template, request

from models import Researcher, Thesis, db

search_bp = Blueprint("search", __name__, url_prefix="/search")


@search_bp.route("/")
def search_page():
    q = request.args.get("q", "").strip()
    institution = request.args.get("institution", "").strip()
    year = request.args.get("year", type=int)
    page = request.args.get("page", 1, type=int)
    per_page = 20

    query = Researcher.query

    if q:
        like_q = f"%{q}%"
        query = query.filter(
            db.or_(
                Researcher.name.ilike(like_q),
                Researcher.name_zh.ilike(like_q),
                Researcher.current_institution.ilike(like_q),
                Researcher.research_areas.ilike(like_q),
            )
        )

    if institution:
        query = query.filter(Researcher.current_institution.ilike(f"%{institution}%"))

    if year:
        # Filter by thesis graduation year
        query = query.join(Thesis).filter(Thesis.year == year)

    total = query.count()
    researchers = query.order_by(Researcher.name).offset((page - 1) * per_page).limit(per_page).all()

    # Get unique institutions for filter dropdown
    institutions = (
        db.session.query(Researcher.current_institution)
        .filter(Researcher.current_institution.isnot(None))
        .distinct()
        .order_by(Researcher.current_institution)
        .all()
    )
    institutions = [i[0] for i in institutions]

    return render_template(
        "search.html",
        researchers=researchers,
        query=q,
        institution=institution,
        year=year,
        total=total,
        page=page,
        per_page=per_page,
        institutions=institutions,
    )


@search_bp.route("/autocomplete")
def autocomplete():
    """Return search suggestions for autocomplete."""
    q = request.args.get("q", "").strip()
    if len(q) < 2:
        return jsonify([])

    like_q = f"%{q}%"
    results = (
        Researcher.query.filter(
            db.or_(
                Researcher.name.ilike(like_q),
                Researcher.name_zh.ilike(like_q),
            )
        )
        .limit(8)
        .all()
    )

    suggestions = [
        {
            "id": r.id,
            "name": r.name,
            "name_zh": r.name_zh,
            "institution": r.current_institution,
        }
        for r in results
    ]
    return jsonify(suggestions)
