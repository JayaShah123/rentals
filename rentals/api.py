import frappe

@frappe.whitelist(allow_guest=True)
def get_emoji():
    return "💻"

def throw_emoji(doc, event):
    frappe.throw("🐍")

def send_payment_reminders():
    pass
import frappe

def test_enqueue():
    frappe.log_error("This job ran from api.py", "Test Background Job")

def get_query_conditions_for_vehicle(user):
    return "name =1"