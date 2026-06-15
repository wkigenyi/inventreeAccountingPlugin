"""InvenTree Accounting plugin — Fineract settings stored in plugin settings."""

from plugin import InvenTreePlugin
from plugin.mixins import SettingsMixin

from inventree_accounting_plugin.settings_defs import PLUGIN_SETTINGS, PLUGIN_SLUG


class InvenTreeAccountingPlugin(SettingsMixin, InvenTreePlugin):
    """Persist Fineract connection and GL automation settings on the InvenTree server."""

    NAME = "InvenTree Accounting"
    SLUG = PLUGIN_SLUG
    TITLE = "Apache Fineract accounting"
    DESCRIPTION = (
        "Stores Fineract API connection details and GL automation configuration "
        "as plugin settings instead of per-client session storage."
    )
    VERSION = "0.1.0"
    AUTHOR = "Wilfred Kigenyi"
    LICENSE = "MIT"
    WEBSITE = "https://github.com/wkigenyi/inventreeAccountingPlugin"

    # InvenTree 0.15+ (plugin settings API used by DepotLedger UI).
    MIN_VERSION = "0.15.0"

    SETTINGS = PLUGIN_SETTINGS
