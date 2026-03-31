import frappe
from issue_tracking.search import IssueSearch

@frappe.whitelist(allow_guest=True)
def search(query):
    print("USER:", frappe.session.user)
    search = IssueSearch()
    return search.search(query)