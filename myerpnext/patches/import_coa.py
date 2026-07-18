import frappe, json, os

def run():
    path = os.path.join(frappe.get_app_path("myerpnext"), "chart_of_accounts", "custom_coa.json")
    with open(path) as f:
        accounts = json.load(f)

    inserted, updated, skipped, root_skipped = 0, 0, 0, 0

    for acc in accounts:
        acc["doctype"] = "Account"

        # Strip system fields
        for sys_field in ["name", "creation", "modified", "idx"]:
            acc.pop(sys_field, None)

        existing_name = frappe.db.get_value(
            "Account",
            {"account_name": acc["account_name"], "company": acc["company"]},
            "name"
        )

        if not existing_name:
            frappe.get_doc(acc).insert(ignore_if_duplicate=True)
            inserted += 1
        else:
            # Load existing doc
            doc = frappe.get_doc("Account", existing_name)

            # ✅ Skip root accounts (cannot be edited)
            if doc.is_group and not doc.parent_account:
                root_skipped += 1
                frappe.logger().info(f"Skipped root account: {acc['account_name']} ({acc['company']})")
                continue

            changed = False
            for field, value in acc.items():
                if field in ["doctype"]:
                    continue
                if doc.get(field) != value:
                    doc.set(field, value)
                    changed = True
            if changed:
                doc.save(ignore_version=True)
                updated += 1
            else:
                skipped += 1

    frappe.msgprint(
        f"COA Import Complete: {inserted} inserted, {updated} updated, {skipped} unchanged, {root_skipped} root skipped"
    )
