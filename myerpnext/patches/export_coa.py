import frappe, json, os
from frappe.utils import cstr

def run():
    # Fetch all accounts as dicts
    accounts = frappe.get_all("Account", fields="*")

    # Convert datetime and other non-serializable fields
    for acc in accounts:
        for key, value in acc.items():
            if hasattr(value, "isoformat"):  # datetime objects
                acc[key] = value.isoformat()

    # Path to JSON file inside app
    path = os.path.join(frappe.get_app_path("myerpnext"), "chart_of_accounts", "custom_coa.json")

    # Write accounts to JSON
    with open(path, "w") as f:
        json.dump(accounts, f, indent=2, default=str)  # default=str handles any leftover types

    frappe.msgprint(f"Exported {len(accounts)} accounts to {path}")
