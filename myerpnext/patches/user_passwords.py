import frappe
from frappe.utils.password import update_password

def execute():
    # Define your users and their desired passwords here
    user_passwords = {
        "store1@motofast.office": "store1@12345",
        "sales1@motofast.office": "sales1@12345",
        "sales2@motofast.office": "sales2@123456",
        "mfg1@motofast.office": "mfg@12345",
        "account1@motofast.office": "account1@12345",
    }

    for email, pwd in user_passwords.items():
        try:
            update_password(email, pwd)
            frappe.logger().info(f"Password set for {email}")
        except Exception as e:
            frappe.log_error(f"Failed to set password for {email}: {e}")
