# Quick Start Guide – CYBERDUDEBIVASH® DOMAIN-BREACH-BEAST

**Premium Enterprise Domain-Wide Breach Scanner**

## Prerequisites

- Python 3.10+
- Docker (recommended for production)

## Local Installation (5 minutes)

1. Clone or download the package
2. Install dependencies:
pip install -r requirements.txt
text3. Set your license environment variables (required):
```bash
# Windows (Command Prompt)
set CYBERDUDEBIVASH_LICENSE_KEY=your-key-here
set CYBERDUDEBIVASH_EXPIRY_DATE=2027-01-29
set CYBERDUDEBIVASH_HARDWARE_HASH=your-machine-hash

# Linux / macOS
export CYBERDUDEBIVASH_LICENSE_KEY=your-key-here
export CYBERDUDEBIVASH_EXPIRY_DATE=2027-01-29
export CYBERDUDEBIVASH_HARDWARE_HASH=your-machine-hash

Scan a domain (basic):textpython domain_breach_beast.py example.comWith export:textpython domain_breach_beast.py dropbox.com --export jsonWith custom rules:textpython domain_breach_beast.py example.com --rules custom_rules.yaml

Docker Quick Start (Recommended)

Build & launch:textdocker-compose up --build
Scan from inside container:textdocker-compose exec beast-cli python domain_breach_beast.py dropbox.com --export json
View viral badge:
Open browser: http://localhost:8000/badge/dropbox.com

First Scan Tips

Use known breached domains for demo: dropbox.com, adobe.com, yahoo.com
Check output: rich table + beast score (90+ = strong security)
Reports saved in ./reports/ folder

Troubleshooting

License error → Set all three env vars in the same terminal
HIBP rate limit → Add real HIBP_API_KEY to config.yaml
No results → Try --verbose flag

Support: iambivash@cyberdudebivash.com