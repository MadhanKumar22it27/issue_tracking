import frappe
def issue_created(doc, method):
    frappe.msgprint(
    msg='Naanthada Leo, Enna panra? File-a ezhutha mudiyala.',
    title='Error',
    raise_exception=FileNotFoundError
	)
    