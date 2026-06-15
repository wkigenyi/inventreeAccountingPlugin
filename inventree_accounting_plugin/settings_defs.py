"""Plugin setting keys shared with the DepotLedger / InvenTree UI."""

# Plugin registry slug (plugins/{SLUG}/… API paths).
PLUGIN_SLUG = "inventree-accounting"

# —— Fineract connection ——

FINERACT_API_URL = "FINERACT_API_URL"
FINERACT_TENANT_ID = "FINERACT_TENANT_ID"
FINERACT_AUTH_MODE = "FINERACT_AUTH_MODE"
FINERACT_USERNAME = "FINERACT_USERNAME"
FINERACT_API_TOKEN = "FINERACT_API_TOKEN"
FINERACT_PASSWORD = "FINERACT_PASSWORD"
FINERACT_OFFICE_ID = "FINERACT_OFFICE_ID"
FINERACT_OFFICE_NAME = "FINERACT_OFFICE_NAME"

# —— GL automation (JSON blobs managed by the UI) ——

ACCOUNTING_CONFIG_JSON = "ACCOUNTING_CONFIG_JSON"
ACCOUNTING_GL_REFS_JSON = "ACCOUNTING_GL_REFS_JSON"

FINERACT_SETTING_KEYS = (
    FINERACT_API_URL,
    FINERACT_TENANT_ID,
    FINERACT_AUTH_MODE,
    FINERACT_USERNAME,
    FINERACT_API_TOKEN,
    FINERACT_PASSWORD,
    FINERACT_OFFICE_ID,
    FINERACT_OFFICE_NAME,
)

PLUGIN_SETTINGS = {
    FINERACT_API_URL: {
        "name": "Fineract API URL",
        "description": (
            "Apache Fineract API base URL. Enter the server root or the full "
            "/fineract-provider/api/v1 path."
        ),
        "default": "",
    },
    FINERACT_TENANT_ID: {
        "name": "Tenant ID",
        "description": "Sent as the Fineract-Platform-TenantId header.",
        "default": "default",
    },
    FINERACT_AUTH_MODE: {
        "name": "Authentication mode",
        "description": "How DepotLedger authenticates to Fineract.",
        "choices": [
            ("token", "API token (Bearer)"),
            ("basic", "Username and password (Basic)"),
        ],
        "default": "token",
    },
    FINERACT_USERNAME: {
        "name": "Username",
        "description": "Required for basic auth; optional label for token auth.",
        "default": "",
    },
    FINERACT_API_TOKEN: {
        "name": "API token",
        "description": "Bearer token when authentication mode is API token.",
        "default": "",
        "hidden": True,
    },
    FINERACT_PASSWORD: {
        "name": "Password",
        "description": "Password when authentication mode is basic.",
        "default": "",
        "hidden": True,
    },
    FINERACT_OFFICE_ID: {
        "name": "Office ID",
        "description": "Branch/office ID from Fineract userdetails after connection verify.",
        "default": "",
        "hidden": True,
    },
    FINERACT_OFFICE_NAME: {
        "name": "Office name",
        "description": "Branch/office name from Fineract userdetails.",
        "default": "",
        "hidden": True,
    },
    ACCOUNTING_CONFIG_JSON: {
        "name": "Accounting automation configuration",
        "description": "JSON document for GL automation rules (managed by DepotLedger).",
        "default": "{}",
        "hidden": True,
    },
    ACCOUNTING_GL_REFS_JSON: {
        "name": "GL idempotency references",
        "description": "JSON map of event keys to Fineract transaction IDs.",
        "default": "{}",
        "hidden": True,
    },
}
