from datetime import datetime, timezone

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Junction table for publication authors
publication_authors = db.Table(
    "publication_authors",
    db.Column(
        "publication_id", db.Integer, db.ForeignKey("publications.id"), primary_key=True
    ),
    db.Column(
        "researcher_id", db.Integer, db.ForeignKey("researchers.id"), primary_key=True
    ),
    db.Column("author_position", db.Integer),
)


class Researcher(db.Model):
    __tablename__ = "researchers"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.Text, nullable=False, index=True)
    name_zh = db.Column(db.Text)
    inspire_id = db.Column(db.Text, unique=True)
    orcid = db.Column(db.Text, unique=True)
    email = db.Column(db.Text)
    hometown = db.Column(db.Text)
    nationality = db.Column(db.Text)
    birth_year = db.Column(db.Integer)
    current_institution = db.Column(db.Text)
    current_position = db.Column(db.Text)
    research_areas = db.Column(db.Text)  # JSON string
    bio = db.Column(db.Text)
    photo_url = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Relationships
    theses = db.relationship("Thesis", backref="researcher", lazy="dynamic")
    students = db.relationship(
        "Relationship",
        foreign_keys="Relationship.advisor_id",
        backref="advisor",
        lazy="dynamic",
    )
    advisors = db.relationship(
        "Relationship",
        foreign_keys="Relationship.student_id",
        backref="student",
        lazy="dynamic",
    )
    publications = db.relationship(
        "Publication", secondary=publication_authors, back_populates="authors"
    )
    acknowledgment_mentions = db.relationship(
        "AcknowledgmentMention",
        foreign_keys="AcknowledgmentMention.mentioned_researcher_id",
        backref="mentioned_researcher",
        lazy="dynamic",
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "name_zh": self.name_zh,
            "inspire_id": self.inspire_id,
            "orcid": self.orcid,
            "current_institution": self.current_institution,
            "current_position": self.current_position,
            "research_areas": self.research_areas,
            "hometown": self.hometown,
            "photo_url": self.photo_url,
            "bio": self.bio,
        }


class Thesis(db.Model):
    __tablename__ = "theses"

    id = db.Column(db.Integer, primary_key=True)
    researcher_id = db.Column(
        db.Integer, db.ForeignKey("researchers.id"), nullable=False
    )
    title = db.Column(db.Text)
    degree = db.Column(db.Text)  # PhD, Master, Bachelor
    institution = db.Column(db.Text)
    year = db.Column(db.Integer)
    acknowledgments = db.Column(db.Text)
    thesis_url = db.Column(db.Text)

    mentions = db.relationship(
        "AcknowledgmentMention", backref="thesis", lazy="dynamic"
    )


class Relationship(db.Model):
    __tablename__ = "relationships"

    id = db.Column(db.Integer, primary_key=True)
    advisor_id = db.Column(
        db.Integer, db.ForeignKey("researchers.id"), nullable=False, index=True
    )
    student_id = db.Column(
        db.Integer, db.ForeignKey("researchers.id"), nullable=False, index=True
    )
    relationship_type = db.Column(db.Text)  # phd_advisor, postdoc_mentor, master_advisor
    start_year = db.Column(db.Integer)
    end_year = db.Column(db.Integer)
    institution = db.Column(db.Text)

    __table_args__ = (
        db.UniqueConstraint("advisor_id", "student_id", "relationship_type"),
    )


class Publication(db.Model):
    __tablename__ = "publications"

    id = db.Column(db.Integer, primary_key=True)
    arxiv_id = db.Column(db.Text, unique=True)
    title = db.Column(db.Text)
    abstract = db.Column(db.Text)
    categories = db.Column(db.Text)
    published_date = db.Column(db.Date)
    journal_ref = db.Column(db.Text)
    inspire_id = db.Column(db.Text, unique=True)

    authors = db.relationship(
        "Researcher", secondary=publication_authors, back_populates="publications"
    )


class AcknowledgmentMention(db.Model):
    __tablename__ = "acknowledgment_mentions"

    id = db.Column(db.Integer, primary_key=True)
    thesis_id = db.Column(db.Integer, db.ForeignKey("theses.id"), nullable=False)
    mentioned_researcher_id = db.Column(
        db.Integer, db.ForeignKey("researchers.id"), nullable=False
    )
    context = db.Column(db.Text)
