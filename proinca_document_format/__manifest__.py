{
    "name": "Proinca Document Format",
    "summary": """Proinca Document Format""",
    "version": "18.0.1.0.0",
    "description": """Proinca Document Format""",
    "author": "Daniel Dominguez",
    "company": "Xtendoo",
    "website": "http://xtendoo.es",
    "category": "Extra Tools",
    "license": "AGPL-3",
    "depends": [
        "base",
        "sale",
        "account",
        "web",
        "account_payment_partner",
        "account_banking_mandate",
        "account_banking_sepa_direct_debit",
    ],
    "data": [
        "views/invoice/invoice_document.xml",
        "views/report_sale_order_document.xml",

    ],
    "installable": True,
    "auto_install": False,
}
