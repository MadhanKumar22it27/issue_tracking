# Copyright (c) 2026, Madhan and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
# from issue_tracking.tasks import send_notification

class Issue(Document):
	def after_insert(self):
		print("This is from issue.py")
		print(self.name)
		frappe.enqueue(
               "issue_tracking.issue_tracking.tasks.send_notification",
               issue_name=self.name,
               queue="short"
		)
	# 	print("Notification task has been enqueued.")
	# def validate(self):
	# 	return
	# 	self.recent()
	# 	# frappe.delete_doc("Issue", "ISS-2026-00003")
	# 	doc = frappe.get_doc("Issue", "ISS-2026-00005")
	# 	old_doc = doc.get_doc_before_save()
	# 	# print(old_doc.status)
	# 	if doc.has_value_changed("status"):
	# 		print("Status has changed")

	# def recent(self):
	# 	if frappe.db.count("Issue") > 0:
	# 		last = frappe.get_last_doc("Issue")
	# 		print(last.issue_title)
	# 	else:
	# 		print("No previous issues exist.")
	
	# def after_insert(self):
	# 	if self.issue_title != "New Issue":
	# 		doc = frappe.new_doc("Issue")
	# 		doc.issue_title = "New Issue"
	# 		doc.description = "This is a new issue."
	# 		doc.reported_by = "Guest"
	# 		doc.insert()
    # def on_update(self):
    #     frappe.publish_realtime("issue_updated",{"issue": self.name, "status":self.status})
        
	# pass