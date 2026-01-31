#!/usr/bin/env python3
"""
CYBERDUDEBIVASH® DOMAIN-BREACH-BEAST – Premium Enterprise Edition
Domain-wide breach & credential leak scanner with AI risk scoring

Version: 1.0.0 (Production Ready)
License: CYBERDUDEBIVASH ENTERPRISE LICENSE – Paid Only

Copyright © 2026 CyberDudeBivash Pvt. Ltd. – Bhubaneswar, Odisha, India
"""

import argparse
import logging
import os
from utils.core import DomainBreachBeast
from typing import Dict, List

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[logging.FileHandler("domain-breach-beast.log"), logging.StreamHandler()]
)
logger = logging.getLogger("domain-breach-beast")

def main():
    parser = argparse.ArgumentParser(description="CYBERDUDEBIVASH® DOMAIN-BREACH-BEAST – Premium Domain Leak Scanner")
    parser.add_argument("domain", help="Domain to scan (e.g., example.com)")
    parser.add_argument("--export", choices=["json", "csv"], help="Export format")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose logging")
    args = parser.parse_args()

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    beast = DomainBreachBeast(args.domain)
    results = beast.scan_domain()
    beast.print_summary()

    if args.export:
        beast.export_report(args.export)

if __name__ == "__main__":
    main()