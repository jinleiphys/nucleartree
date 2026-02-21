"""Tree visualization API routes."""

from flask import Blueprint, jsonify, render_template, request

from models import Relationship, Researcher, db

tree_bp = Blueprint("tree", __name__, url_prefix="/tree")


def _build_subtree_down(researcher_id, depth=0, max_depth=5, visited=None):
    """Build tree downward (advisor -> students)."""
    if visited is None:
        visited = set()
    if researcher_id in visited or depth > max_depth:
        return None
    visited.add(researcher_id)

    researcher = Researcher.query.get(researcher_id)
    if not researcher:
        return None

    node = {
        "id": researcher.id,
        "name": researcher.name,
        "name_zh": researcher.name_zh,
        "institution": researcher.current_institution,
        "position": researcher.current_position,
        "children": [],
    }

    student_rels = Relationship.query.filter_by(advisor_id=researcher_id).all()
    for rel in student_rels:
        child = _build_subtree_down(rel.student_id, depth + 1, max_depth, visited)
        if child:
            child["relationship_type"] = rel.relationship_type
            node["children"].append(child)

    return node


def _build_full_tree(researcher_id, max_depth_up=10, max_depth_down=5):
    """Build a full tree: find the root ancestor, then build downward."""
    visited = set()
    current_id = researcher_id

    # Walk up to find the root
    for _ in range(max_depth_up):
        advisor_rels = Relationship.query.filter_by(student_id=current_id).all()
        if not advisor_rels:
            break
        # Follow the first (primary) advisor
        parent_id = advisor_rels[0].advisor_id
        if parent_id in visited:
            break
        visited.add(current_id)
        current_id = parent_id

    root_id = current_id
    tree = _build_subtree_down(root_id, max_depth=max_depth_down)

    return tree, root_id


@tree_bp.route("/")
def tree_page():
    researcher_id = request.args.get("root", type=int)
    return render_template("tree.html", root_id=researcher_id)


@tree_bp.route("/api/data")
def tree_data():
    """Return tree JSON data for D3.js visualization."""
    researcher_id = request.args.get("root", type=int)

    if not researcher_id:
        # Default: pick the researcher with the most students
        top = (
            db.session.query(Relationship.advisor_id, db.func.count(Relationship.id).label("cnt"))
            .group_by(Relationship.advisor_id)
            .order_by(db.text("cnt DESC"))
            .first()
        )
        if top:
            researcher_id = top[0]
        else:
            return jsonify({"error": "No data available"}), 404

    tree, root_id = _build_full_tree(researcher_id)
    if not tree:
        return jsonify({"error": "Researcher not found"}), 404

    return jsonify({
        "tree": tree,
        "root_id": root_id,
        "focus_id": researcher_id,
    })


@tree_bp.route("/api/ancestors/<int:researcher_id>")
def ancestors(researcher_id):
    """Return the ancestor chain for a researcher."""
    chain = []
    current_id = researcher_id
    visited = set()

    while current_id and current_id not in visited:
        visited.add(current_id)
        researcher = Researcher.query.get(current_id)
        if not researcher:
            break
        chain.append(researcher.to_dict())
        rel = Relationship.query.filter_by(student_id=current_id).first()
        current_id = rel.advisor_id if rel else None

    chain.reverse()
    return jsonify(chain)


@tree_bp.route("/api/distance")
def distance():
    """Calculate academic distance between two researchers."""
    id_a = request.args.get("a", type=int)
    id_b = request.args.get("b", type=int)

    if not id_a or not id_b:
        return jsonify({"error": "Provide both ?a= and ?b= researcher IDs"}), 400

    if id_a == id_b:
        return jsonify({"distance": 0, "path": [id_a]})

    # BFS to find shortest path
    from collections import deque

    queue = deque([(id_a, [id_a])])
    visited = {id_a}

    while queue:
        current, path = queue.popleft()
        # Get all neighbors (advisors and students)
        neighbors = set()
        for rel in Relationship.query.filter_by(student_id=current).all():
            neighbors.add(rel.advisor_id)
        for rel in Relationship.query.filter_by(advisor_id=current).all():
            neighbors.add(rel.student_id)

        for neighbor in neighbors:
            if neighbor == id_b:
                full_path = path + [neighbor]
                # Fetch names for the path
                named_path = []
                for pid in full_path:
                    r = Researcher.query.get(pid)
                    named_path.append({"id": pid, "name": r.name if r else "Unknown"})
                return jsonify({"distance": len(full_path) - 1, "path": named_path})

            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return jsonify({"distance": -1, "path": [], "message": "No connection found"})
