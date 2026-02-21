"""Google Scholar scraper for supplementary researcher info."""

import logging
import time

from models import Researcher, db

logger = logging.getLogger(__name__)


class GoogleScholarScraper:
    """Supplement researcher data with Google Scholar info.

    Uses the `scholarly` library. Note: Google Scholar may rate-limit or
    block automated requests. Use sparingly and consider proxy rotation.
    """

    def __init__(self):
        self._scholarly = None

    @property
    def scholarly(self):
        if self._scholarly is None:
            try:
                from scholarly import scholarly
                self._scholarly = scholarly
            except ImportError:
                logger.warning(
                    "scholarly library not installed. Run: pip install scholarly"
                )
                raise
        return self._scholarly

    def search_author(self, name):
        """Search Google Scholar for an author by name."""
        try:
            results = self.scholarly.search_author(name)
            author = next(results, None)
            if author:
                return self.scholarly.fill(author)
            return None
        except Exception as e:
            logger.error(f"Google Scholar search error for '{name}': {e}")
            return None

    def enrich_researcher(self, researcher):
        """Supplement a researcher's data from Google Scholar."""
        if not researcher.name:
            return False

        author = self.search_author(researcher.name)
        if not author:
            return False

        # Update fields only if currently empty
        if not researcher.current_institution and author.get("affiliation"):
            researcher.current_institution = author["affiliation"]

        if not researcher.bio:
            interests = author.get("interests", [])
            if interests:
                researcher.bio = f"Research interests: {', '.join(interests)}"

        if not researcher.photo_url and author.get("url_picture"):
            researcher.photo_url = author["url_picture"]

        db.session.commit()
        time.sleep(2)  # rate limiting
        return True

    def enrich_all(self, limit=10):
        """Enrich multiple researchers. Returns count of enriched records."""
        researchers = Researcher.query.filter(
            (Researcher.bio.is_(None)) | (Researcher.current_institution.is_(None))
        ).limit(limit).all()

        enriched = 0
        for r in researchers:
            if self.enrich_researcher(r):
                enriched += 1
                logger.info(f"Enriched: {r.name}")
            time.sleep(3)

        return enriched
