"""Unit tests for DigiCrem Unified Product Registry & Autonomous Promotion Hub v1.0."""

from __future__ import annotations

import shutil
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from hub import REGISTRY_PATH, build_seo_site, load_registry, run_daily, save_registry


class TestDigiCremPromoHub(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="dc_hub_"))
        self.reg = self.tmp / "products_registry.json"
        shutil.copy(REGISTRY_PATH, self.reg)
        self.docs = self.tmp / "docs"
        self.outbox = self.tmp / "outbox"

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_01_registry_has_10_live_connectors(self) -> None:
        data = load_registry(self.reg)
        self.assertGreaterEqual(len(data["products"]), 10)
        channels = {p["channel"] for p in data["products"]}
        self.assertTrue({"apify", "odoo", "zoho", "render_shopify"}.issubset(channels))

    def test_02_build_seo_site_generates_valid_html_sitemap_and_rss(self) -> None:
        stats = build_seo_site(self.reg, self.docs)
        self.assertEqual(stats["pages_built"], 10)
        self.assertTrue((self.docs / "index.html").is_file())
        self.assertTrue((self.docs / "robots.txt").is_file())
        ET.parse(self.docs / "sitemap.xml")
        ET.parse(self.docs / "feed.xml")
        self.assertTrue((self.docs / "p" / "tender-intel-portal.html").is_file())

    def test_03_dynamic_new_connector_enters_seo_and_rotation(self) -> None:
        data = load_registry(self.reg)
        data["products"].append(
            {
                "id": "new_shopify_connector",
                "name": "DigiCrem New Shopify Sync",
                "channel": "shopify",
                "url": "https://digicrem.com/shopify-sync",
                "buy_url": "https://digicrem.com/shopify-sync",
                "price": "$29/mo",
                "region": "GLOBAL",
                "category": "Shopify",
                "pain_point": "Manual inventory sync fails across channels.",
                "keywords": ["Shopify sync", "DigiCrem"],
                "active": True,
            }
        )
        save_registry(data, self.reg)
        stats = build_seo_site(self.reg, self.docs)
        self.assertEqual(stats["pages_built"], 11)
        self.assertTrue((self.docs / "p" / "new-shopify-connector.html").is_file())

    def test_04_run_daily_rotates_and_writes_outbox(self) -> None:
        r0 = run_daily(self.reg, self.docs, self.outbox, day_override=0)
        r1 = run_daily(self.reg, self.docs, self.outbox, day_override=1)
        self.assertNotEqual(r0["promoted_product"], r1["promoted_product"])
        self.assertTrue(Path(r0["outbox_file"]).is_file())


if __name__ == "__main__":
    unittest.main()
