import frappe, json, os
from frappe.utils import cstr

def run():
    # Fetch all Item Groups with parent info
    item_groups = frappe.get_all(
        "Item Group",
        fields=["name", "item_group_name", "parent_item_group", "is_group", "lft", "rgt"]
    )

    # Add doctype key
    for ig in item_groups:
        ig["doctype"] = "Item Group"

    # Path to JSON file inside app
    path = os.path.join(frappe.get_app_path("myerpnext"), "item_group", "item_group.json")

    # Write Item Groups to JSON
    with open(path, "w") as f:
        json.dump(item_groups, f, indent=2, default=str)

    frappe.msgprint(f"Exported {len(item_groups)} Item Groups to {path}")
