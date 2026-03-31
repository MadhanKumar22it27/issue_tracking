import frappe
def event_has_permission(doc, user=None, permission_type=None):
    # when reading a document allow if event is Public
    if permission_type == "read" and doc.event_type == "Public":
        frappe.msgprint("Public event, allowing read access")
        return True

    # when writing a document allow if event owned by user
    if permission_type == "write" and doc.owner == user:
        frappe.msgprint("User is owner, allowing write access")
        return True

    return False