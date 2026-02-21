"""Initialize the database with schema and optional seed data."""

import json

from app import create_app
from models import (
    AcknowledgmentMention,
    Relationship,
    Researcher,
    Thesis,
    db,
)


def seed_sample_data():
    """Insert sample nuclear physics researchers for demonstration."""
    researchers = [
        Researcher(
            name="Ulrich Heinz",
            inspire_id="INSPIRE-00065637",
            current_institution="Ohio State University",
            current_position="Distinguished University Professor",
            research_areas=json.dumps(
                ["relativistic heavy-ion physics", "quark-gluon plasma", "hydrodynamics"]
            ),
            bio="Leading theorist in relativistic heavy-ion physics and QGP hydrodynamics.",
        ),
        Researcher(
            name="Berndt Müller",
            inspire_id="INSPIRE-00114076",
            current_institution="Duke University / BNL",
            current_position="Professor Emeritus / Former Associate Lab Director",
            research_areas=json.dumps(
                ["QCD", "quark-gluon plasma", "heavy-ion collisions"]
            ),
            bio="Pioneer in theoretical nuclear physics and QGP research.",
        ),
        Researcher(
            name="Steffen A. Bass",
            inspire_id="INSPIRE-00067811",
            current_institution="Duke University",
            current_position="Professor of Physics",
            research_areas=json.dumps(
                ["heavy-ion collisions", "transport theory", "Bayesian analysis"]
            ),
            bio="Expert in transport models for heavy-ion collisions and Bayesian parameter estimation.",
        ),
        Researcher(
            name="Chun Shen",
            inspire_id="INSPIRE-00306196",
            current_institution="Wayne State University",
            current_position="Associate Professor",
            research_areas=json.dumps(
                ["relativistic hydrodynamics", "heavy-ion collisions", "QGP"]
            ),
            bio="Specialist in viscous hydrodynamic modeling of heavy-ion collisions.",
        ),
        Researcher(
            name="Huichao Song",
            name_zh="宋慧超",
            inspire_id="INSPIRE-00282190",
            current_institution="Peking University",
            current_position="Professor",
            research_areas=json.dumps(
                ["hydrodynamics", "heavy-ion collisions", "QGP transport"]
            ),
            bio="Leading researcher in viscous hydrodynamics applied to RHIC and LHC collisions.",
        ),
        Researcher(
            name="Björn Schenke",
            inspire_id="INSPIRE-00286876",
            current_institution="Brookhaven National Laboratory",
            current_position="Physicist",
            research_areas=json.dumps(
                ["color glass condensate", "IP-Glasma", "heavy-ion collisions"]
            ),
            bio="Developer of the IP-Glasma model for initial state dynamics in heavy-ion collisions.",
        ),
        Researcher(
            name="Charles Gale",
            inspire_id="INSPIRE-00065620",
            current_institution="McGill University",
            current_position="James McGill Professor",
            research_areas=json.dumps(
                ["thermal radiation", "heavy-ion collisions", "QGP"]
            ),
            bio="Expert in electromagnetic probes of the quark-gluon plasma.",
        ),
        Researcher(
            name="Sangyong Jeon",
            inspire_id="INSPIRE-00071131",
            current_institution="McGill University",
            current_position="Professor",
            research_areas=json.dumps(
                ["QCD", "heavy-ion collisions", "MUSIC hydro"]
            ),
            bio="Co-developer of the MUSIC hydrodynamic framework.",
        ),
        Researcher(
            name="Jacquelyn Noronha-Hostler",
            inspire_id="INSPIRE-00386955",
            current_institution="University of Illinois",
            current_position="Associate Professor",
            research_areas=json.dumps(
                ["heavy-ion collisions", "hydrodynamics", "initial conditions"]
            ),
            bio="Researcher in event-by-event hydrodynamics and initial-state fluctuations.",
        ),
        Researcher(
            name="Volker Koch",
            inspire_id="INSPIRE-00071948",
            current_institution="Lawrence Berkeley National Laboratory",
            current_position="Senior Scientist",
            research_areas=json.dumps(
                ["QCD phase diagram", "fluctuations", "heavy-ion collisions"]
            ),
            bio="Expert on conserved charge fluctuations and the QCD phase structure.",
        ),
    ]

    for r in researchers:
        db.session.add(r)
    db.session.flush()

    # Create advisor-student relationships
    relationships = [
        # Heinz's students
        Relationship(
            advisor_id=researchers[0].id,
            student_id=researchers[3].id,
            relationship_type="phd_advisor",
            institution="Ohio State University",
        ),
        Relationship(
            advisor_id=researchers[0].id,
            student_id=researchers[4].id,
            relationship_type="phd_advisor",
            institution="Ohio State University",
        ),
        # Müller's students
        Relationship(
            advisor_id=researchers[1].id,
            student_id=researchers[2].id,
            relationship_type="phd_advisor",
            institution="Duke University",
        ),
        # Gale's students
        Relationship(
            advisor_id=researchers[6].id,
            student_id=researchers[5].id,
            relationship_type="phd_advisor",
            institution="McGill University",
        ),
        # Jeon's students
        Relationship(
            advisor_id=researchers[7].id,
            student_id=researchers[5].id,
            relationship_type="postdoc_mentor",
            institution="McGill University",
        ),
        # Bass's students
        Relationship(
            advisor_id=researchers[2].id,
            student_id=researchers[8].id,
            relationship_type="phd_advisor",
            institution="Duke University",
        ),
    ]

    for rel in relationships:
        db.session.add(rel)

    # Add sample theses
    theses = [
        Thesis(
            researcher_id=researchers[3].id,
            title="Viscous QGP Hydrodynamics and Flow at RHIC and LHC",
            degree="PhD",
            institution="Ohio State University",
            year=2014,
        ),
        Thesis(
            researcher_id=researchers[4].id,
            title="Causal Viscous Hydrodynamics for Relativistic Heavy Ion Collisions",
            degree="PhD",
            institution="Ohio State University",
            year=2009,
        ),
        Thesis(
            researcher_id=researchers[5].id,
            title="Collective Flow in Heavy-Ion Collisions from the Color Glass Condensate",
            degree="PhD",
            institution="McGill University",
            year=2008,
        ),
    ]

    for t in theses:
        db.session.add(t)

    # Add a sample acknowledgment mention
    db.session.flush()
    mention = AcknowledgmentMention(
        thesis_id=theses[0].id,
        mentioned_researcher_id=researchers[0].id,
        context="I am deeply grateful to my advisor Prof. Ulrich Heinz for his guidance and support.",
    )
    db.session.add(mention)

    db.session.commit()
    print(f"Seeded {len(researchers)} researchers, {len(relationships)} relationships, {len(theses)} theses.")


def init_database(seed=True):
    app = create_app()
    with app.app_context():
        db.create_all()
        print("Database tables created.")
        if seed and Researcher.query.count() == 0:
            seed_sample_data()


if __name__ == "__main__":
    init_database()
