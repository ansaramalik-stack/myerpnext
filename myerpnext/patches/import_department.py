import frappe, json, os, traceback
from frappe import _

def run():
    path = os.path.join(frappe.get_app_path("myerpnext"), "department", "department.json")
    if not os.path.exists(path):
        frappe.msgprint(_("Department JSON not found: {0}").format(path))
        return

    with open(path) as f:
        nodes = json.load(f)

    # Build lookup by name (JSON uses "name" as identifier)
    by_name = {n["name"]: dict(n) for n in nodes}

    # Normalize and strip system fields
    for n in by_name.values():
        n["doctype"] = "Department"
        for sys_field in ["creation", "modified", "idx", "lft", "rgt"]:
            n.pop(sys_field, None)

    remaining = set(by_name.keys())
    inserted = updated = skipped = root_skipped = 0
    progress = True

    # Iteratively create/update nodes while progress is made
    while remaining and progress:
        progress = False
        for name in list(remaining):
            dept = by_name[name]
            parent = dept.get("parent_department") or ""

            # Only process if parent is empty or parent exists in DB
            if parent and not frappe.db.exists("Department", parent):
                # parent not yet in DB, skip for now
                continue

            try:
                if frappe.db.exists("Department", name):
                    doc = frappe.get_doc("Department", name)

                    # If this is a true root department (no parent) and is a group, skip updating structural root
                    if doc.is_group and not doc.parent_department:
                        root_skipped += 1
                        remaining.discard(name)
                        progress = True
                        continue

                    changed = False
                    for field, value in dept.items():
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
                    # Insert new department (parent exists or is empty)
                    doc = frappe.get_doc(dept)
                    doc.flags.ignore_mandatory = True
                    doc.flags.ignore_permissions = True
                    doc.insert()
                    inserted += 1

                remaining.discard(name)
                progress = True

            except Exception:
                # Log and remove from remaining to avoid infinite loop
                frappe.log_error(message=f"Failed processing Department {name}", title="Department Import Error", data=traceback.format_exc())
                remaining.discard(name)
                progress = True

    # Report any unprocessed nodes (likely missing parents)
    if remaining:
        missing_parents = set()
        for name in remaining:
            missing_parents.add(by_name[name].get("parent_department"))
        frappe.log_error(message=f"Department import incomplete. Could not process {len(remaining)} items. Missing parents: {missing_parents}", title="Department Import Incomplete")
        frappe.msgprint(_("Department Import incomplete. Could not process {0} items. Check error log for missing parents.").format(len(remaining)))

    frappe.msgprint(f"Department Import: {inserted} inserted, {updated} updated, {skipped} unchanged, {root_skipped} root skipped")
