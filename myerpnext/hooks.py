app_name = "myerpnext"
app_title = "Myerpnext"
app_publisher = "Ansar"
app_description = "My erpnext16 Customizations"
app_email = "ansar@motofast.office"
app_license = "mit"






fixtures = [
    {
        "doctype": "Role",
        "filters": [["is_custom", "=", 1]]
    },
    {
        "doctype": "User",
        "filters": [["email", "in", [
            "account1@motofast.office",
            "mfg1@motofast.office",
            "sales2@motofast.office",
            "sales1@motofast.office",
            "store1@motofast.office"
        ]]]
    }
]




patches = [
    "myerpnext.patches.set_user_passwords"
]


