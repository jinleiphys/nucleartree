"""arXiv API scraper for nuclear physics papers."""

import logging
import time

import arxiv

from models import Publication, db

logger = logging.getLogger(__name__)


class ArxivScraper:
    """Fetch nuclear physics papers from arXiv."""

    def __init__(self):
        self.client = arxiv.Client(page_size=50, delay_seconds=3.0)

    def search_papers(self, category="nucl-th", max_results=50):
        """Search arXiv for papers in a given category."""
        search = arxiv.Search(
            query=f"cat:{category}",
            max_results=max_results,
            sort_by=arxiv.SortCriterion.SubmittedDate,
            sort_order=arxiv.SortOrder.Descending,
        )
        results = []
        for result in self.client.results(search):
            results.append(result)
        return results

    def import_papers(self, category="nucl-th", max_results=50):
        """Import arXiv papers into the database."""
        papers = self.search_papers(category=category, max_results=max_results)
        imported = 0

        for paper in papers:
            arxiv_id = paper.entry_id.split("/abs/")[-1]
            # Normalize: remove version suffix for dedup
            base_id = arxiv_id.split("v")[0] if "v" in arxiv_id else arxiv_id

            if Publication.query.filter_by(arxiv_id=base_id).first():
                continue

            categories = ",".join(cat.term if hasattr(cat, "term") else str(cat) for cat in paper.categories)
            journal_ref = paper.journal_ref if hasattr(paper, "journal_ref") else None

            pub = Publication(
                arxiv_id=base_id,
                title=paper.title,
                abstract=paper.summary,
                categories=categories,
                published_date=paper.published.date() if paper.published else None,
                journal_ref=journal_ref,
            )
            db.session.add(pub)
            imported += 1

        db.session.commit()
        logger.info(f"Imported {imported} papers from arXiv category {category}.")
        return imported

    def search_by_author(self, author_name, max_results=20):
        """Search arXiv for papers by a specific author."""
        search = arxiv.Search(
            query=f'au:"{author_name}"',
            max_results=max_results,
            sort_by=arxiv.SortCriterion.SubmittedDate,
            sort_order=arxiv.SortOrder.Descending,
        )
        results = []
        for result in self.client.results(search):
            results.append(
                {
                    "arxiv_id": result.entry_id.split("/abs/")[-1],
                    "title": result.title,
                    "authors": [a.name for a in result.authors],
                    "abstract": result.summary,
                    "published": result.published.isoformat() if result.published else None,
                    "categories": [cat.term if hasattr(cat, "term") else str(cat) for cat in result.categories],
                    "pdf_url": result.pdf_url,
                }
            )
        return results
