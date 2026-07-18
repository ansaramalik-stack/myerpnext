import frappe, json, os
from frappe.utils import cstr

def run():
    # Fetch all Departments with parent info
    departments = frappe.get_all(
        "Department",
        fields=["name", "department_name", "company", "parent_department", "is_group", "lft", "rgt"]
    )

    # Add doctype key
    for dept in departments:
        dept["doctype"] = "Department"

    # Path to JSON file inside app
    path = os.path.join(frappe.get_app_path("myerpnext"), "department", "department.json")

    # Write Departments to JSON
    with open(path, "w") as f:
        json.dump(departments, f, indent=2, default=str)

    frappe.msgprint(f"Exported {len(departments)} Departments to {path}")
