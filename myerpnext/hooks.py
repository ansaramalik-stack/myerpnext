app_name = "myerpnext"
app_title = "Myerpnext"
app_publisher = "Ansar"
app_description = "My erpnext16 Customizations"
app_email = "ansar@motofast.office"
app_license = "mit"


fixtures = [
    {
        "doctype": "User",
        "filters": [["email", "in", [
            "account1@motofast.office",
            "mfg1@motofast.office",
            "sales2@motofast.office",
            "sales1@motofast.office",
            "store1@motofast.office"
        ]]]
    },
   
   
    {"doctype": "Company"},
    {"doctype": "Stock Settings"},
    {"doctype": "Buying Settings"},
    {"doctype": "Bank"},

    {"dt": "Custom Field", "filters": [["dt", "=", "Purchase Invoice"]]},
    {"dt": "Property Setter", "filters": [["doc_type", "=", "Purchase Invoice"]]},
    {"dt": "Custom Field", "filters": [["dt", "=", "Item"]]},
    {"dt": "Property Setter", "filters": [["doc_type", "=", "Item"]]}
]






patches = [
            "myerpnext.patches.set_user_passwords"

]


after_install = "myerpnext.patches.import_coa.run"
after_migrate = "myerpnext.patches.import_coa.run"





after_install = "myerpnext.patches.import_item_group.run"
after_migrate = "myerpnext.patches.import_item_group.run"


after_install = "myerpnext.patches.import_department.run"
after_migrate = "myerpnext.patches.import_department.run"