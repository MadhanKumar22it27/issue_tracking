import frappe
def cleanup_logs():
    frappe.db.delete("Error Log")
    frappe.db.commit()