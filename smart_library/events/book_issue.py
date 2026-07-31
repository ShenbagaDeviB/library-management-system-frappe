import frappe

def validate_dates(doc, method):
    if doc.due_date and doc.issue_date:
        if doc.due_date < doc.issue_date:
            frappe.throw("Due Date cannot be before Issue Date")