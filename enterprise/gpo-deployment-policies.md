# Enterprise PDPL, Local Ollama & Silent Browser GPO Deployment Guide (Arabic / GCC & Global)

This guide helps IT administrators, InfoSec teams, and enterprise procurement leads roll out bilingual RTL AI translation across Windows (`GPO` / `Microsoft Intune`) and macOS (`Jamf` / MDM) fleets while meeting **Saudi SDAIA PDPL**, **UAE PDPL**, **GDPR**, and corporate NDA requirements.

---

## 1. Zero-Cloud & Browser-Local Architecture Checklist

| Layer | Where Parsing Runs | Recommended Sovereign Configuration |
| :--- | :--- | :--- |
| **DOCX / Markdown / EPUB / SRT** | 100% locally in browser RAM (zero raw file upload) | Pair with local Ollama or regional Azure OpenAI BYOK |
| **Webpage Bilingual / Hover (`Alt+Hover`) / Input (`Alt+I`)** | Local Manifest V3 DOM segmentation | Configure `Never Translate` rules for internal ERP/banking intranets |
| **Private LLM Inference** | Local Ollama (`http://localhost:11434`, e.g., `aya-expanse:8b`, `qwen2.5:14b`) or corporate Azure OpenAI (UAE North / Qatar / EU / US) | Zero BYOK surcharge on Free and Team licenses |

Download the full **16-Item Enterprise IT Security Checksheet** ready for InfoSec review:
- **Arabic (SDAIA PDPL / UAE PDPL)**: [CSV](https://deeptranslate.ai/api/security-checksheet?lang=ar&format=csv) · [Markdown](https://deeptranslate.ai/api/security-checksheet?lang=ar&format=md)
- **English (Global / SOC2 / NDA)**: [CSV](https://deeptranslate.ai/api/security-checksheet?lang=en&format=csv) · [Markdown](https://deeptranslate.ai/api/security-checksheet?lang=en&format=md)
- Full Data-Flow Matrix: [deeptranslate.ai/ar/security](https://deeptranslate.ai/ar/security)

---

## 2. Silent Company-Wide Browser Extension Deployment (GPO / Intune / Jamf)

### Google Chrome (`ExtensionInstallForcelist`)
```json
{
  "ExtensionInstallForcelist": [
    "noofnfniimcnghnkonpdlhlaeaocidbi;https://clients2.google.com/service/update2/crx"
  ]
}
```

### Microsoft Edge (`ExtensionInstallForcelist`)
```json
{
  "ExtensionInstallForcelist": [
    "kmgagplooofkpbdbchailpjckecmobhg;https://edge.microsoft.com/extensionwebstorebase/v1/crx"
  ]
}
```

### Mozilla Firefox (`distribution/policies.json`)
```json
{
  "policies": {
    "ExtensionSettings": {
      "deeptranslate-web-translator@deeptranslate.ai": {
        "installation_mode": "force_installed",
        "install_url": "https://addons.mozilla.org/firefox/downloads/latest/deeptranslate-web-translator/latest.xpi"
      }
    }
  }
}
```

For air-gapped networks without store access, follow the 4-step offline ZIP setup guide at [deeptranslate.ai/ar/download](https://deeptranslate.ai/ar/download).

---

## 3. Team Licensing, Shared Glossaries & ROI Calculator

- **Self-Serve Team License (2–500 seats)**: Team Pro (`$6.66/seat/mo` annual, `~25 SAR / 24.5 AED`) and Team Max (`$16.67/seat/mo` annual) with Stripe formal invoices, automatic seat proration, and Admin-managed Team Shared Glossaries synced across Chrome, Edge, Firefox & Web.
- **Volume / Annual PO Licensing (20–500+ seats)**: Purchase Orders, bilingual quotes, and wire invoicing via `support@deeptranslate.ai`.
- **Interactive SAR/AED/USD ROI Calculator & Manager Approval Email**: [deeptranslate.ai/ar/for-teams](https://deeptranslate.ai/ar/for-teams) | [deeptranslate.ai/for-teams](https://deeptranslate.ai/for-teams)
