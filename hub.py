"""DigiCrem Unified Product Registry & Autonomous Promotion Hub (v1.0 — Zero Dependencies, Pure Python Stdlib).

Commands:
  python hub.py list                                   # List all registered connectors
  python hub.py add --id my_app --name "..." --channel apify --url "https://..." --price "$19" --pain "..." --keywords "k1,k2"
  python hub.py build-seo                              # Generate static SEO site (docs/), sitemap.xml, robots.txt, RSS feed.xml
  python hub.py run-daily                              # Rotate today's connector -> generate posts -> auto-publish to Telegram/Dev.to/Make/LinkedIn -> save outbox
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parent
REGISTRY_PATH = ROOT / "products_registry.json"
DOCS_DIR = ROOT / "docs"
OUTBOX_DIR = ROOT / "outbox"
USER_AGENT = "Mozilla/5.0 (compatible; DigiCremPromoHub/1.0)"


def load_registry(path: Path = REGISTRY_PATH) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def save_registry(data: Dict[str, Any], path: Path = REGISTRY_PATH) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _http_post_json(url: str, payload: Dict[str, Any], extra_headers: Dict[str, str] | None = None, timeout: int = 20) -> Dict[str, Any]:
    headers = {"Content-Type": "application/json", "User-Agent": USER_AGENT}
    if extra_headers:
        headers.update(extra_headers)
    req = urllib.request.Request(url, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
        try:
            return json.loads(raw)
        except Exception:
            return {"status": resp.status, "body": raw[:200]}


def build_seo_site(registry_path: Path = REGISTRY_PATH, docs_dir: Path = DOCS_DIR) -> Dict[str, Any]:
    reg = load_registry(registry_path)
    base_url = reg.get("hub_base_url", "https://digicrem1.github.io/digicrem-promo-hub").rstrip("/")
    products = [p for p in reg.get("products", []) if p.get("active", True)]

    pages_dir = docs_dir / "p"
    pages_dir.mkdir(parents=True, exist_ok=True)

    cards_html = []
    sitemap_urls = [f"{base_url}/"]
    rss_items = []
    now_rfc = dt.datetime.now(dt.timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")

    for prod in products:
        slug = _slugify(prod["id"])
        page_url = f"{base_url}/p/{slug}.html"
        sitemap_urls.append(page_url)

        name = html.escape(prod["name"])
        channel = html.escape(prod["channel"].upper())
        price = html.escape(prod["price"])
        pain = html.escape(prod["pain_point"])
        url = html.escape(prod["url"])
        buy_url = html.escape(prod.get("buy_url") or prod["url"])
        kws = ", ".join(prod.get("keywords", []))
        kws_esc = html.escape(kws)

        cards_html.append(
            f'<div class="card"><div class="tag">{channel} • {price}</div>'
            f'<h2><a href="p/{slug}.html">{name}</a></h2>'
            f'<p>{pain}</p>'
            f'<a class="btn" href="{buy_url}" target="_blank" rel="noopener">Launch / Try Now →</a></div>'
        )

        # Individual SEO landing page with JSON-LD SoftwareApplication schema
        ld_json = json.dumps(
            {
                "@context": "https://schema.org",
                "@type": "SoftwareApplication",
                "name": prod["name"],
                "applicationCategory": prod.get("category", "BusinessApplication"),
                "url": prod["url"],
                "description": prod["pain_point"],
                "offers": {"@type": "Offer", "price": prod["price"]},
            },
            ensure_ascii=False,
        )
        detail_html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8" /><meta name="viewport" content="width=device-width,initial-scale=1" />
<title>{name} | DigiCrem Autonomous Connectors</title>
<meta name="description" content="{pain} Price: {price}. Keywords: {kws_esc}" />
<script type="application/ld+json">{ld_json}</script>
<style>body{{font-family:system-ui,sans-serif;background:#0b1120;color:#e2e8f0;margin:0;padding:16px;}}.wrap{{max-width:740px;margin:0 auto;}}.card{{background:#1e293b;border-radius:14px;padding:22px;}}h1{{color:#38bdf8;font-size:1.4rem;margin:6px 0 10px;}}.tag{{font-size:0.78rem;color:#34d399;font-weight:700;}}.btn{{display:inline-block;margin-top:14px;padding:12px 18px;background:#10b981;color:#0b1120;font-weight:800;border-radius:9px;text-decoration:none;}}a.back{{color:#38bdf8;text-decoration:none;font-size:0.86rem;}}</style>
</head><body><div class="wrap"><p><a class="back" href="../index.html">← All DigiCrem Connectors</a></p>
<div class="card"><div class="tag">{channel} • {price}</div><h1>{name}</h1>
<p style="line-height:1.6;">{pain}</p>
<p style="font-size:0.84rem;color:#94a3b8;">Topics: {kws_esc}</p>
<a class="btn" href="{buy_url}" target="_blank" rel="noopener">Open Official Product Page →</a></div></div></body></html>"""
        (pages_dir / f"{slug}.html").write_text(detail_html, encoding="utf-8")

        rss_items.append(
            f"<item><title>{name}</title><link>{page_url}</link><description>{pain} ({price})</description><pubDate>{now_rfc}</pubDate></item>"
        )

    growth_nav = ""
    growth_dir = docs_dir / "growth"
    if (growth_dir / "index.html").is_file():
        growth_nav = '<div class="card"><div class="tag">WORKFLOW GUIDES</div><h2><a href="growth/">Six practical automation and integration guides</a></h2><p>Windows automation, agent evidence, catalog changes, API validation, payment reconciliation and scoped implementation.</p><a class="btn" href="growth/">Explore the guides</a></div>'
        sitemap_urls.append(f"{base_url}/growth/")
        for growth_page in sorted(growth_dir.glob("*.html")):
            if growth_page.name != "index.html" and re.fullmatch(r"[a-z0-9-]+\.html", growth_page.name):
                sitemap_urls.append(f"{base_url}/growth/{growth_page.name}")

    index_html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8" /><meta name="viewport" content="width=device-width,initial-scale=1" />
<title>DigiCrem Autonomous Connectors &amp; AI Agents — Apify, Odoo 18, Zoho, Shopify</title>
<meta name="description" content="Self-serve AI connectors and economic intelligence engines for GeM/PSU tenders, Odoo 18 ERP, Apify Store, Zoho Marketplace, and Shopify." />
<style>body{{font-family:system-ui,sans-serif;background:#0b1120;color:#e2e8f0;margin:0;padding:16px;}}.wrap{{max-width:820px;margin:0 auto;}}h1{{color:#38bdf8;font-size:1.5rem;}}.card{{background:#1e293b;border-radius:12px;padding:16px;margin-bottom:12px;}}.tag{{font-size:0.75rem;color:#34d399;font-weight:700;}}h2{{margin:6px 0;font-size:1.08rem;}}h2 a{{color:#f8fafc;text-decoration:none;}}p{{font-size:0.9rem;color:#cbd5e1;}}.btn{{display:inline-block;padding:8px 14px;background:#0ea5e9;color:#0b1120;font-weight:700;border-radius:8px;text-decoration:none;font-size:0.84rem;}}</style>
</head><body><div class="wrap"><h1>DigiCrem Autonomous Connectors Hub ({len(products)} Live Products)</h1>
<p>Plug-and-play self-serve connectors across Apify Store, Odoo 18 Apps Store, Zoho Marketplace, and Render/Shopify.</p>
{growth_nav}{''.join(cards_html)}</div></body></html>"""
    (docs_dir / "index.html").write_text(index_html, encoding="utf-8")
    (docs_dir / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base_url}/sitemap.xml\n", encoding="utf-8")

    sm_items = "".join(f"<url><loc>{u}</loc><changefreq>weekly</changefreq></url>" for u in sitemap_urls)
    (docs_dir / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm_items}</urlset>',
        encoding="utf-8",
    )
    rss_xml = f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>DigiCrem Connectors</title><link>{base_url}/</link><description>Autonomous AI &amp; ERP Connectors</description>{"".join(rss_items)}</channel></rss>'
    (docs_dir / "feed.xml").write_text(rss_xml, encoding="utf-8")
    return {"pages_built": len(products), "sitemap_urls": len(sitemap_urls), "docs_dir": str(docs_dir)}


def generate_multi_platform_posts(prod: Dict[str, Any], hub_base_url: str) -> Dict[str, str]:
    slug = _slugify(prod["id"])
    hub_page = f"{hub_base_url.rstrip('/')}/p/{slug}.html"
    tags = " ".join(f"#{re.sub(r'[^A-Za-z0-9]', '', k)}" for k in prod.get("keywords", [])[:4])
    linkedin = (
        f"🚨 {prod['name']} ({prod['channel'].upper()} — {prod['price']})\n\n"
        f"Problem: {prod['pain_point']}\n\n"
        f"We built a 100% self-serve, zero-setup tool to solve this in seconds.\n"
        f"Try it live: {prod['url']}\n"
        f"Full details & catalog: {hub_page}\n\n"
        f"{tags} #DigiCrem #Automation"
    )
    x_post = (
        f"{prod['name']}: {prod['pain_point'][:120]} — Try self-serve ({prod['price']}): {prod['url']} {tags}"
    )
    devto_md = (
        f"# Solving {prod['category']} Bottlenecks with {prod['name']}\n\n"
        f"**The real operational pain:** {prod['pain_point']}\n\n"
        f"### Automated Self-Serve Solution\n"
        f"- **Platform:** {prod['channel'].upper()}\n"
        f"- **Pricing:** {prod['price']}\n"
        f"- **Direct Link:** [{prod['name']}]({prod['url']})\n"
        f"- **DigiCrem Hub Page:** [{hub_page}]({hub_page})\n\n"
        f"Built by DigiCrem for zero-touch production workflows."
    )
    return {
        "product_id": prod["id"],
        "product_name": prod["name"],
        "channel": prod["channel"],
        "linkedin_telegram": linkedin,
        "x_post": x_post,
        "devto_title": f"{prod['name']} — Automated {prod['category']} Connector",
        "devto_markdown": devto_md,
        "hub_page": hub_page,
        "direct_url": prod["url"],
    }


def dispatch_posts(posts: Dict[str, str]) -> Dict[str, Any]:
    res: Dict[str, Any] = {}

    # 1. Telegram Bot API
    tg_tok = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    tg_chat = os.getenv("TELEGRAM_CHAT_ID", "").strip()
    if tg_tok and tg_chat:
        try:
            res["telegram"] = _http_post_json(
                f"https://api.telegram.org/bot{tg_tok}/sendMessage",
                {"chat_id": tg_chat, "text": posts["linkedin_telegram"]},
            )
        except Exception as exc:
            res["telegram_error"] = str(exc)
    else:
        res["telegram"] = "SKIPPED_NO_SECRET"

    # 2. Dev.to API (Free instant Google-indexed SEO articles!)
    devto_key = os.getenv("DEVTO_API_KEY", "").strip()
    if devto_key:
        try:
            res["devto"] = _http_post_json(
                "https://dev.to/api/articles",
                {
                    "article": {
                        "title": posts["devto_title"],
                        "published": True,
                        "body_markdown": posts["devto_markdown"],
                        "tags": ["automation", "saas", "ai", "productivity"],
                        "canonical_url": posts["hub_page"],
                    }
                },
                extra_headers={"api-key": devto_key},
            )
        except Exception as exc:
            res["devto_error"] = str(exc)
    else:
        res["devto"] = "SKIPPED_NO_SECRET"

    # 3. Make.com / Zapier / Buffer Webhook (LinkedIn / X / WhatsApp)
    make_url = os.getenv("MAKE_WEBHOOK_URL", "").strip()
    if make_url:
        try:
            res["make_webhook"] = _http_post_json(make_url, posts)
        except Exception as exc:
            res["make_webhook_error"] = str(exc)
    else:
        res["make_webhook"] = "SKIPPED_NO_SECRET"

    return res


def run_daily(registry_path: Path = REGISTRY_PATH, docs_dir: Path = DOCS_DIR, outbox_dir: Path = OUTBOX_DIR, day_override: int | None = None) -> Dict[str, Any]:
    seo_stats = build_seo_site(registry_path, docs_dir)
    reg = load_registry(registry_path)
    products = [p for p in reg.get("products", []) if p.get("active", True)]
    if not products:
        raise ValueError("No active products in registry.")

    day_num = day_override if day_override is not None else dt.datetime.now(dt.timezone.utc).timetuple().tm_yday
    chosen = products[day_num % len(products)]
    posts = generate_multi_platform_posts(chosen, reg.get("hub_base_url", ""))
    pub = dispatch_posts(posts)

    outbox_dir.mkdir(parents=True, exist_ok=True)
    today_str = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    out_md = outbox_dir / f"{today_str}_{chosen['id']}.md"
    out_md.write_text(
        f"# Daily Promo Outbox ({today_str}) — {chosen['name']}\n\n"
        f"## LinkedIn / Telegram / WhatsApp\n\n{posts['linkedin_telegram']}\n\n"
        f"## X / Twitter\n\n{posts['x_post']}\n\n"
        f"## Dev.to / Medium SEO Article\n\n{posts['devto_markdown']}\n",
        encoding="utf-8",
    )

    # On Windows, auto-copy today's LinkedIn/Telegram post to clipboard for 1-second Ctrl+V!
    if sys.platform.startswith("win"):
        try:
            subprocess.run(["clip"], input=posts["linkedin_telegram"].encode("utf-8"), check=False)
        except Exception:
            pass

    return {"date": today_str, "promoted_product": chosen["id"], "seo": seo_stats, "publish": pub, "outbox_file": str(out_md)}


def main() -> None:
    ap = argparse.ArgumentParser(description="DigiCrem Unified Product Registry & Autonomous Promotion Hub v1.0")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="List all registered DigiCrem connectors")
    sub.add_parser("build-seo", help="Rebuild static SEO hub, sitemap.xml, robots.txt & RSS feed")
    sub.add_parser("run-daily", help="Run daily SEO rebuild + multi-channel promo rotation")

    p_add = sub.add_parser("add", help="Register a new connector into the promotion hub")
    p_add.add_argument("--id", required=True)
    p_add.add_argument("--name", required=True)
    p_add.add_argument("--channel", required=True, choices=["apify", "odoo", "zoho", "shopify", "render", "web"])
    p_add.add_argument("--url", required=True)
    p_add.add_argument("--price", default="Self-Serve")
    p_add.add_argument("--region", default="GLOBAL")
    p_add.add_argument("--category", default="Automation Connector")
    p_add.add_argument("--pain", required=True, help="Core customer pain point solved")
    p_add.add_argument("--keywords", default="", help="Comma-separated SEO keywords")

    args = ap.parse_args()
    if args.cmd == "list":
        reg = load_registry()
        for idx, p in enumerate(reg["products"], 1):
            print(f"{idx}. [{p['channel'].upper()}] {p['name']} ({p['price']}) -> {p['url']}")
    elif args.cmd == "add":
        reg = load_registry()
        entry = {
            "id": _slugify(args.id).replace("-", "_"),
            "name": args.name,
            "channel": args.channel,
            "url": args.url,
            "buy_url": args.url,
            "price": args.price,
            "region": args.region,
            "category": args.category,
            "pain_point": args.pain,
            "keywords": [k.strip() for k in args.keywords.split(",") if k.strip()],
            "active": True,
        }
        reg["products"] = [p for p in reg["products"] if p["id"] != entry["id"]] + [entry]
        save_registry(reg)
        stats = build_seo_site()
        print(json.dumps({"status": "ADDED_AND_SEO_REBUILT", "product": entry["id"], "seo": stats}, indent=2))
    elif args.cmd == "build-seo":
        print(json.dumps(build_seo_site(), indent=2))
    elif args.cmd == "run-daily":
        print(json.dumps(run_daily(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
