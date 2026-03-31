from frappe.search.sqlite_search import SQLiteSearch
import frappe


class IssueSearch(SQLiteSearch):

    # SQLite index file
    INDEX_NAME = "issue_search.db"

    # Search schema
    INDEX_SCHEMA = {
        "metadata_fields": ["owner", "status"],
        "tokenizer": "unicode61 remove_diacritics 2 tokenchars '-_'",
    }

    # Only index Issue doctype
    INDEXABLE_DOCTYPES = {
        "Issue": {
            "fields": [
                "name",
                {"title": "issue_title"},
                {"content": "description"},
                "modified",
                "owner",
                "status",
            ],
            "filters": {"status": ("!=", "Closed")},
        },
    }

    def get_search_filters(self):
        return {"owner": frappe.session.user}
    
# issue_tracking/search.py

from issue_tracking.search import IssueSearch

def update_index(doc, method=None):
    s = IssueSearch()
    s.build_index()