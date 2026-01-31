# CYBERDUDEBIVASH® DOMAIN-BREACH-BEAST

**Premium Enterprise Domain-Wide Breach & Leak Scanner**

Zero-trust tool that scans entire domains for leaked credentials, dark web mentions, password reuse, and emerging threats — with AI risk scoring, remediation, real-time alerts, viral badges, and enterprise security features.

## License
Paid only. See LICENSE file for full terms.

## Quick Start (Docker Recommended)

1. Build & start the stack:
docker-compose up --build
text2. Scan a domain (CLI):
docker-compose exec beast-cli python domain_breach_beast.py example.com --export json
text3. Access API & Badge:
- API: http://localhost:8000/scan (POST {"domain": "example.com"})
- Viral Badge: http://localhost:8000/badge/example.com (embed as <img src="...">)

## Environment Variables (Required for License & APIs)
CYBERDUDEBIVASH_LICENSE_KEY=CYBER-2026-XXXX-YYYY-ZZZZ
CYBERDUDEBIVASH_EXPIRY_DATE=2027-01-29
CYBERDUDEBIVASH_HARDWARE_HASH=your-machine-hash
HIBP_API_KEY=your-hibp-key
AI_API_KEY=your-grok-or-openai-key
text## Features
- Domain-wide breach scanning (HIBP + dark web sources)
- AI risk scoring (0–100) + remediation suggestions
- Viral Domain Beast Score badge (embeddable SVG)
- JSON/CSV export
- Real-time alerts (Slack/Teams/SIEM)
- Custom rules via YAML
- Enterprise logging & audit

## Support & Licensing
Email: iambivash@cyberdudebivash.com  
Website: https://www.cyberdudebivash.com  
GitHub: https://github.com/cyberdudebivash/CYBERDUDEBIVASH-DOMAIN-BREACH-BEAST

© 2026 CyberDudeBivash Pvt. Ltd.