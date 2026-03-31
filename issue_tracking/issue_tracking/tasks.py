import frappe

def send_notification(issue_name):
    print("This is from tasks.py")
    # issue = frappe.get_doc("Issue", issue_name)
    frappe.sendmail(
        recipients=["madhan241125@gmail.com"],
        subject=f"New Issue Created: {issue_name}",
        message=f"A new issue has been created with the title: {issue_name}"
    )