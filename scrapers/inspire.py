"""INSPIRE-HEP API scraper for nuclear physics authors and relationships."""

import json
import logging
import time

import requests

from models import Publication, Relationship, Researcher, db

logger = logging.getLogger(__name__)

INSPIRE_API = "https://inspirehep.net/api"


class InspireScraper:
    """Fetch author data and advisor relationships from INSPIRE-HEP."""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def _get(self, url, params=None):
        """Make a rate-limited GET request."""
        time.sleep(0.5)  # respect rate limits
        resp = self.session.get(url, params=params, timeout=30)
        resp.raise_for_status()
        return resp.json()

    def search_authors(self, query="arxiv_categories:nucl-th", size=25, page=1):
        """Search for authors in a given arXiv category."""
        params = {"q": query, "size": size, "page": page, "fields": "ids,name,positions,advisors,arxiv_categories"}
        data = self._get(f"{INSPIRE_API}/authors", params=params)
        return data.get("hits", {}).get("hits", [])

    def get_author(self, inspire_id):
        """Fetch a single author record by INSPIRE ID (recid or control number)."""
        data = self._get(f"{INSPIRE_API}/authors/{inspire_id}")
        return data.get("metadata", data)

    def import_author(self, inspire_record):
        """Import an INSPIRE author record into the database. Returns the Researcher."""
        meta = inspire_record if "control_number" in inspire_record else inspire_record.get("metadata", inspire_record)

        control_number = str(meta.get("control_number", ""))
        inspire_id = f"INSPIRE-{control_number}" if control_number else None

        # Check if already exists
        if inspire_id:
            existing = Researcher.query.filter_by(inspire_id=inspire_id).first()
            if existing:
                return existing

        # Extract name
        name_data = meta.get("name", {})
        preferred = name_data.get("preferred_name", "")
        value = name_data.get("value", "")
        name = preferred or value
        if not name:
            return None

        # If name is "Last, First", convert to "First Last"
        if "," in name and not preferred:
            parts = name.split(",", 1)
            name = f"{parts[1].strip()} {parts[0].strip()}"

        # Extract ORCID
        orcid = None
        for id_entry in meta.get("ids", []):
            if id_entry.get("schema") == "ORCID":
                orcid = id_entry.get("value")
                break

        # Extract current position
        positions = meta.get("positions", [])
        current_inst = None
        current_pos = None
        for pos in positions:
            if pos.get("current", False):
                current_inst = pos.get("institution")
                current_pos = pos.get("rank")
                break
        if not current_inst and positions:
            current_inst = positions[0].get("institution")
            current_pos = positions[0].get("rank")

        # Extract research areas
        areas = meta.get("arxiv_categories", [])

        researcher = Researcher(
            name=name,
            inspire_id=inspire_id,
            orcid=orcid,
            current_institution=current_inst,
            current_position=current_pos,
            research_areas=json.dumps(areas) if areas else None,
        )
        db.session.add(researcher)
        db.session.flush()
        return researcher

    def import_advisors(self, inspire_record, student_researcher):
        """Import advisor relationships for a given author record."""
        meta = inspire_record if "control_number" in inspire_record else inspire_record.get("metadata", inspire_record)
        advisors = meta.get("advisors", [])
        imported = 0

        for adv in advisors:
            adv_name = adv.get("name", "")
            if not adv_name:
                continue

            # Convert "Last, First" format
            if "," in adv_name:
                parts = adv_name.split(",", 1)
                adv_name = f"{parts[1].strip()} {parts[0].strip()}"

            degree_type = adv.get("degree_type", "phd")
            rel_type = {
                "phd": "phd_advisor",
                "master": "master_advisor",
                "other": "postdoc_mentor",
            }.get(degree_type, "phd_advisor")

            # Find or create advisor
            advisor_ids = adv.get("ids", [])
            advisor_recid = None
            for aid in advisor_ids:
                if aid.get("schema") == "INSPIRE ID":
                    advisor_recid = aid.get("value")
                    break

            advisor_inspire_id = f"INSPIRE-{advisor_recid}" if advisor_recid else None

            advisor = None
            if advisor_inspire_id:
                advisor = Researcher.query.filter_by(inspire_id=advisor_inspire_id).first()
            if not advisor:
                advisor = Researcher.query.filter_by(name=adv_name).first()
            if not advisor:
                advisor = Researcher(name=adv_name, inspire_id=advisor_inspire_id)
                db.session.add(advisor)
                db.session.flush()

            # Create relationship if not exists
            existing_rel = Relationship.query.filter_by(
                advisor_id=advisor.id,
                student_id=student_researcher.id,
                relationship_type=rel_type,
            ).first()
            if not existing_rel:
                rel = Relationship(
                    advisor_id=advisor.id,
                    student_id=student_researcher.id,
                    relationship_type=rel_type,
                )
                db.session.add(rel)
                imported += 1

        db.session.commit()
        return imported

    def import_nuclear_authors(self, category="nucl-th", max_pages=3, page_size=25):
        """Bulk import nuclear physics authors from INSPIRE-HEP."""
        total_imported = 0
        for page in range(1, max_pages + 1):
            logger.info(f"Fetching INSPIRE authors page {page} for {category}...")
            try:
                hits = self.search_authors(
                    query=f"arxiv_categories:{category}", size=page_size, page=page
                )
            except requests.RequestException as e:
                logger.error(f"INSPIRE API error on page {page}: {e}")
                break

            if not hits:
                break

            for hit in hits:
                meta = hit.get("metadata", hit)
                researcher = self.import_author(meta)
                if researcher:
                    self.import_advisors(meta, researcher)
                    total_imported += 1

            db.session.commit()
            logger.info(f"Page {page}: imported/updated {len(hits)} authors.")

        return total_imported

    def get_author_publications(self, inspire_author_id, size=10):
        """Fetch publications for an author from INSPIRE-HEP."""
        # The author ID in the URL is the control_number
        recid = inspire_author_id.replace("INSPIRE-", "") if inspire_author_id.startswith("INSPIRE-") else inspire_author_id
        params = {
            "q": f"a {recid}",
            "size": size,
            "sort": "mostrecent",
            "fields": "titles,arxiv_eprints,abstracts,publication_info,control_number",
        }
        try:
            data = self._get(f"{INSPIRE_API}/literature", params=params)
            return data.get("hits", {}).get("hits", [])
        except requests.RequestException as e:
            logger.error(f"Error fetching publications for {inspire_author_id}: {e}")
            return []

    def import_publications(self, researcher):
        """Import publications for a researcher."""
        if not researcher.inspire_id:
            return 0

        pubs = self.get_author_publications(researcher.inspire_id)
        imported = 0

        for pub in pubs:
            meta = pub.get("metadata", pub)
            titles = meta.get("titles", [])
            title = titles[0].get("title") if titles else None
            if not title:
                continue

            arxiv_eprints = meta.get("arxiv_eprints", [])
            arxiv_id = arxiv_eprints[0].get("value") if arxiv_eprints else None
            inspire_pub_id = str(meta.get("control_number", ""))

            # Skip if already exists
            if arxiv_id and Publication.query.filter_by(arxiv_id=arxiv_id).first():
                continue
            if inspire_pub_id and Publication.query.filter_by(inspire_id=inspire_pub_id).first():
                continue

            abstracts = meta.get("abstracts", [])
            abstract = abstracts[0].get("value") if abstracts else None

            categories = ""
            if arxiv_eprints:
                categories = ",".join(arxiv_eprints[0].get("categories", []))

            journal_ref = None
            pub_info = meta.get("publication_info", [])
            if pub_info:
                ji = pub_info[0]
                journal_ref = f"{ji.get('journal_title', '')} {ji.get('journal_volume', '')} ({ji.get('year', '')})"

            publication = Publication(
                arxiv_id=arxiv_id,
                title=title,
                abstract=abstract,
                categories=categories,
                journal_ref=journal_ref,
                inspire_id=inspire_pub_id,
            )
            db.session.add(publication)
            db.session.flush()

            if researcher not in publication.authors:
                publication.authors.append(researcher)

            imported += 1

        db.session.commit()
        return imported
