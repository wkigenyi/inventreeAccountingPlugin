# InvenTree Accounting Plugin

InvenTree plugin that stores **Apache Fineract** connection settings and **GL automation** configuration as server-side plugin settings (InvenTree `PluginSetting` records), instead of keeping them in a browser session cookie.

Built for use with [DepotLedger](https://github.com/wkigenyi/inventreeAccountingPlugin) (Next.js UI).

## Features

- Fineract API URL, tenant, auth mode, credentials (hidden), and verified office metadata
- JSON blobs for GL automation rules and idempotency references
- Editable from **System settings → Plugins → InvenTree Accounting** in DepotLedger
- Settings exposed via InvenTree REST: `GET/PATCH /api/plugins/inventree-accounting/settings/…`

## Requirements

- InvenTree **0.15.0** or newer
- Plugin support enabled on the InvenTree server
- Staff user to install and activate the plugin

## Install from GitHub (VCS URL)

In DepotLedger go to **System settings → Plugins → Install**, or use the InvenTree API:

```http
POST /api/plugins/install/
Content-Type: application/json

{
  "url": "https://github.com/wkigenyi/inventreeAccountingPlugin.git",
  "confirm": true
}
```

Then **activate** the plugin:

```http
PATCH /api/plugins/inventree-accounting/activate/
Content-Type: application/json

{ "active": true }
```

Reload plugins if prompted:

```http
POST /api/plugins/reload/
{ "force_reload": true }
```

## Install for local development

From your InvenTree virtualenv:

```bash
git clone https://github.com/wkigenyi/inventreeAccountingPlugin.git
cd inventreeAccountingPlugin
pip install -e .
```

Restart InvenTree and activate **InvenTree Accounting** in the plugin list.

## Plugin settings

| Key | Purpose |
|-----|---------|
| `FINERACT_API_URL` | Fineract API base URL |
| `FINERACT_TENANT_ID` | Tenant header (default `default`) |
| `FINERACT_AUTH_MODE` | `token` or `basic` |
| `FINERACT_USERNAME` | Basic auth username / token label |
| `FINERACT_API_TOKEN` | Bearer token (hidden) |
| `FINERACT_PASSWORD` | Basic auth password (hidden) |
| `FINERACT_OFFICE_ID` | Office ID after connection verify (hidden) |
| `FINERACT_OFFICE_NAME` | Office name (hidden) |
| `ACCOUNTING_CONFIG_JSON` | GL automation config JSON (hidden) |
| `ACCOUNTING_GL_REFS_JSON` | Idempotency map JSON (hidden) |

Hidden keys are managed by the DepotLedger admin UI; they are not shown on InvenTree’s auto-generated plugin settings page.

## Publishing to GitHub

```bash
git add .
git commit -m "Add InvenTree Accounting plugin with Fineract settings"
git push -u origin main
```

Tag releases for version pinning:

```bash
git tag v0.1.0
git push origin v0.1.0
```

Install a specific tag via VCS URL:

```json
{
  "url": "https://github.com/wkigenyi/inventreeAccountingPlugin.git",
  "version": "v0.1.0",
  "confirm": true
}
```

## License

MIT — see [LICENSE](LICENSE).
