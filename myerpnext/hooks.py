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
    {
        "doctype": "Item Group"
    },
    {
        "doctype": "Warehouse"
    },
    {
        "doctype": "Company"
    },
    {
        "doctype": "Account"
    },
    {
        "doctype": "Accounts Settings"   
    },
    {
        "doctype": "Cost Center"
    },
    {
        "doctype": "Stock Settings"
    },
    {
        "doctype": "Buying Settings"
    },
    {
        "doctype": "Bank"
    },
    {
        "doctype": "Department"
    }
]

patches = [
    "myerpnext.patches.set_user_passwords"
]








