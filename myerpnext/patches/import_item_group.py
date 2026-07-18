import frappe, json, os
from frappe import _

def run():
    path = os.path.join(frappe.get_app_path("myerpnext"), "item_group", "item_group.json")
    with open(path) as f:
        item_groups = json.load(f)

    # Build lookup by name (JSON uses "name" as identifier)
    by_name = {ig["name"]: dict(ig) for ig in item_groups}

    # Ensure minimal root exists in JSON
    root_name = "All Item Groups"
    if root_name not in by_name:
        by_name[root_name] = {
            "name": root_name,
            "item_group_name": root_name,
            "parent_item_group": "",
            "is_group": 1,
            "doctype": "Item Group"
        }

    # Prepare list of nodes to process (copy of values)
    nodes = list(by_name.values())

    # Normalize and strip system fields from JSON copy
    for ig in nodes:
        ig["doctype"] = "Item Group"
        for sys_field in ["creation", "modified", "idx", "lft", "rgt"]:
            ig.pop(sys_field, None)

    inserted = updated = skipped = root_skipped = 0

    # Ensure root exists in DB first
    if not frappe.db.exists("Item Group", root_name):
        root_doc = frappe.get_doc(by_name[root_name])
        root_doc.flags.ignore_mandatory = True
        root_doc.flags.ignore_permissions = True
        root_doc.insert()
        inserted += 1

    # Iteratively create/update nodes while progress is made
    remaining = {ig["name"] for ig in nodes}
    progress = True
    while remaining and progress:
        progress = False
        for name in list(remaining):
            ig = by_name[name]
            parent = ig.get("parent_item_group") or ""

            # If parent is empty or parent exists in DB, we can process this node
            if not parent or frappe.db.exists("Item Group", parent):
                # If record exists by name, update it
                if frappe.db.exists("Item Group", name):
                    doc = frappe.get_doc("Item Group", name)

                    # Skip true root if present in DB
                    if doc.is_group and not doc.parent_item_group:
                        root_skipped += 1
                        remaining.discard(name)
                        progress = True
                        continue

                    changed = False
                    for field, value in ig.items():
                        if field == "doctype":
                            continue
                        if doc.get(field) != value:
                            doc.set(field, value)
                            changed = True
                    if changed:
                        doc.save(ignore_version=True, ignore_permissions=True)
                        updated += 1
                    else:
                        skipped += 1
                else:
                    # Insert new record (parent exists)
                    doc = frappe.get_doc(ig)
                    doc.flags.ignore_mandatory = True
                    doc.flags.ignore_permissions = True
                    doc.insert()
                    inserted += 1

                remaining.discard(name)
                progress = True

    # Anything left in remaining could not be processed because parent(s) missing from JSON
    if remaining:
        missing_parents = set()
        for name in remaining:
            missing_parents.add(by_name[name].get("parent_item_group"))
        frappe.log_error(message=f"Item Group import incomplete. Could not process {len(remaining)} items. Missing parents: {missing_parents}")
        frappe.msgprint(_("Item Group Import incomplete. Could not process {0} items. Check error log for missing parents.").format(len(remaining)))

    frappe.msgprint(
        f"Item Group Import Complete: {inserted} inserted, {updated} updated, {skipped} unchanged, {root_skipped} root skipped"
    )
