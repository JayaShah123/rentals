import frappe

def execute():
    # Fetch all vehicles with the fields needed for the title
    vehicles = frappe.get_all("Vehicle", fields=["name", "make", "model", "year"])
    
    for v in vehicles:
        # Calculate the title manually in the patch
        new_title = f"{v.make} {v.model}, {v.year}"
        
        # Update the database directly (faster and safer for patches)
        frappe.db.set_value("Vehicle", v.name, "title", new_title, update_modified=False)

    frappe.db.commit()