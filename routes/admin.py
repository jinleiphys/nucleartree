"""Admin routes for data import and management."""

import logging

from flask import Blueprint, flash, jsonify, redirect, render_template, request, url_for

from models import Researcher, Relationship, Publication, db
from scrapers.inspire import InspireScraper
from scrapers.arxiv_scraper import ArxivScraper

logger = logging.getLogger(__name__)

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/")
def dashboard():
    stats = {
        "researchers": Researcher.query.count(),
        "relationships": Relationship.query.count(),
        "publications": Publication.query.count(),
    }
    return render_template("admin.html", stats=stats)


@admin_bp.route("/import/inspire", methods=["POST"])
def import_inspire():
    """Trigger INSPIRE-HEP import."""
    category = request.form.get("category", "nucl-th")
    max_pages = int(request.form.get("max_pages", 2))

    scraper = InspireScraper()
    try:
        count = scraper.import_nuclear_authors(category=category, max_pages=max_pages)
        flash(f"Imported {count} authors from INSPIRE-HEP ({category}).", "success")
    except Exception as e:
        logger.error(f"INSPIRE import error: {e}")
        flash(f"Import error: {e}", "error")

    return redirect(url_for("admin.dashboard"))


@admin_bp.route("/import/arxiv", methods=["POST"])
def import_arxiv():
    """Trigger arXiv paper import."""
    category = request.form.get("category", "nucl-th")
    max_results = int(request.form.get("max_results", 50))

    scraper = ArxivScraper()
    try:
        count = scraper.import_papers(category=category, max_results=max_results)
        flash(f"Imported {count} papers from arXiv ({category}).", "success")
    except Exception as e:
        logger.error(f"arXiv import error: {e}")
        flash(f"Import error: {e}", "error")

    return redirect(url_for("admin.dashboard"))


@admin_bp.route("/import/inspire-author", methods=["POST"])
def import_single_author():
    """Import a single author by INSPIRE ID or name search."""
    inspire_id = request.form.get("inspire_id", "").strip()
    name = request.form.get("name", "").strip()

    scraper = InspireScraper()

    try:
        if inspire_id:
            record = scraper.get_author(inspire_id)
            researcher = scraper.import_author(record)
            if researcher:
                scraper.import_advisors(record, researcher)
                db.session.commit()
                flash(f"Imported author: {researcher.name}", "success")
            else:
                flash("Could not import author.", "error")
        elif name:
            hits = scraper.search_authors(query=f'name "{name}"', size=5)
            imported = 0
            for hit in hits:
                meta = hit.get("metadata", hit)
                researcher = scraper.import_author(meta)
                if researcher:
                    scraper.import_advisors(meta, researcher)
                    imported += 1
            db.session.commit()
            flash(f"Imported {imported} authors matching '{name}'.", "success")
        else:
            flash("Provide an INSPIRE ID or name.", "error")
    except Exception as e:
        logger.error(f"Single author import error: {e}")
        flash(f"Import error: {e}", "error")

    return redirect(url_for("admin.dashboard"))


@admin_bp.route("/api/stats")
def api_stats():
    return jsonify({
        "researchers": Researcher.query.count(),
        "relationships": Relationship.query.count(),
        "publications": Publication.query.count(),
    })
