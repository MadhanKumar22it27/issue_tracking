import frappe
from frappe.search.full_text_search import FullTextSearch


class IssueSearch(FullTextSearch):

    def get_schema(self):
        from whoosh.fields import Schema, TEXT, ID

        return Schema(
            name=ID(stored=True),
            content=TEXT(stored=True)
        )

    def get_id(self):
        return "name"

    def get_items_to_index(self):
        issues = frappe.get_all("Issue", pluck="name")
        docs = []

        for issue in issues:
            docs.append(self.get_document_to_index(issue))

        return docs

    def get_document_to_index(self, name):
        issue = frappe.get_doc("Issue", name)

        return frappe._dict(
            name=issue.name,
            content=(issue.issue_title or "") + " " + (issue.description or "")
        )

    def parse_result(self, result):
        return result["name"]