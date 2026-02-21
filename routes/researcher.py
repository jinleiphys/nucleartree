"""Researcher profile routes."""

import json

from flask import Blueprint, render_template, abort

from models import (
    AcknowledgmentMention,
    Relationship,
    Researcher,
    Thesis,
    db,
)

researcher_bp = Blueprint("researcher", __name__, url_prefix="/researcher")


@researcher_bp.route("/<int:researcher_id>")
def profile(researcher_id):
    researcher = Researcher.query.get_or_404(researcher_id)

    # Parse research areas JSON
    research_areas = []
    if researcher.research_areas:
        try:
            research_areas = json.loads(researcher.research_areas)
        except (json.JSONDecodeError, TypeError):
            research_areas = [researcher.research_areas]

    # Get advisor relationships
    advisor_rels = Relationship.query.filter_by(student_id=researcher.id).all()
    advisors = []
    for rel in advisor_rels:
        adv = Researcher.query.get(rel.advisor_id)
        if adv:
            advisors.append({"researcher": adv, "type": rel.relationship_type, "institution": rel.institution})

    # Get student relationships
    student_rels = Relationship.query.filter_by(advisor_id=researcher.id).all()
    students = []
    for rel in student_rels:
        stu = Researcher.query.get(rel.student_id)
        if stu:
            students.append({"researcher": stu, "type": rel.relationship_type, "institution": rel.institution})

    # Academic siblings: other students of the same advisors
    siblings = []
    advisor_ids = [rel.advisor_id for rel in advisor_rels]
    if advisor_ids:
        sibling_rels = Relationship.query.filter(
            Relationship.advisor_id.in_(advisor_ids),
            Relationship.student_id != researcher.id,
        ).all()
        seen = set()
        for rel in sibling_rels:
            if rel.student_id not in seen:
                sib = Researcher.query.get(rel.student_id)
                if sib:
                    siblings.append(sib)
                    seen.add(rel.student_id)

    # Cohort: researchers who graduated the same year from the same institution
    theses = Thesis.query.filter_by(researcher_id=researcher.id).all()
    cohort = []
    for thesis in theses:
        if thesis.year and thesis.institution:
            cohort_theses = Thesis.query.filter(
                Thesis.institution == thesis.institution,
                Thesis.year == thesis.year,
                Thesis.researcher_id != researcher.id,
            ).all()
            for ct in cohort_theses:
                peer = Researcher.query.get(ct.researcher_id)
                if peer:
                    cohort.append(peer)

    # Acknowledgment mentions (who this researcher thanked)
    mentions_given = []
    for thesis in theses:
        for m in thesis.mentions:
            mentioned = Researcher.query.get(m.mentioned_researcher_id)
            if mentioned:
                mentions_given.append({"researcher": mentioned, "context": m.context})

    # Acknowledgment mentions (who thanked this researcher)
    mentions_received = AcknowledgmentMention.query.filter_by(
        mentioned_researcher_id=researcher.id
    ).all()
    thanked_by = []
    for m in mentions_received:
        thesis = Thesis.query.get(m.thesis_id)
        if thesis:
            author = Researcher.query.get(thesis.researcher_id)
            if author:
                thanked_by.append({"researcher": author, "context": m.context})

    # Publications
    publications = researcher.publications[:20]

    return render_template(
        "researcher.html",
        researcher=researcher,
        research_areas=research_areas,
        advisors=advisors,
        students=students,
        siblings=siblings,
        cohort=cohort,
        theses=theses,
        mentions_given=mentions_given,
        thanked_by=thanked_by,
        publications=publications,
    )
