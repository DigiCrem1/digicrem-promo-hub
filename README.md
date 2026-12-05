# DigiCrem | Practical automation guides

A public entry point for evaluating bounded automation and integration workflows. Start with an example, verify the current product scope, then decide whether to use a published API or request a scoped pilot.

**[Explore all six workflow guides](https://digicrem.com/growth/)** ? **[Prepare a project enquiry](https://digicrem.com/growth/enquiry)**

| Workflow | What to evaluate | Start here |
| --- | --- | --- |
| Windows automation (DESCO) | Authorized desktop tasks and independent result readback | [Windows guide](https://digicrem.com/growth/desco) ? [Current billing catalog](https://digicrem.com/api/v1/billing/desco-pricing) |
| Agent task evidence (ATVSP) | Authority, delegation, acceptance criteria and evidence for agent workflows | [Agent evidence guide](https://digicrem.com/growth/atvsp) |
| Catalog snapshot comparison (Apify) | Compare successive complete customer-owned JSON snapshots; not web crawling | [Catalog guide](https://digicrem.com/growth/apify) ? [Actor listing](https://apify.com/digicrem/digicrem-catalog-delta-intelligence) |
| REST data quality (RapidAPI) | CSV cleaning and catalog-change integration evaluation | [API guide](https://digicrem.com/growth/rapidapi) |
| x402 accounting reconciliation | Match payment evidence before producing accounting drafts; integration lab | [Reconciliation guide](https://digicrem.com/growth/x402) |
| Scoped automation services | Define input, expected output, acceptance criteria and handoff before quoting | [Services guide](https://digicrem.com/services/) |

## Example: compare two catalog snapshots

Illustrative records, not a provider API payload or a claim of a live customer run:

| SKU | Baseline price | Current price | Expected interpretation |
| --- | ---: | ---: | --- |
| A | 100 | 110 | Changed |
| B | 200 | ? | Missing; removal requires repeated complete scans |
| C | ? | 150 | Added |

Use stable product IDs and complete exports. The first Actor run creates a baseline; submit the later snapshot in a separate run. Removals require at least two complete successful misses. An incomplete supplier export can make a product appear removed incorrectly. Check the Actor's actual input schema and limits before sending data. Review its actual output before modifying inventory.

## Example: scope an automation pilot

Describe the business requirement, available input, expected output, objective acceptance criteria, and preferred timeline. For example, an authorized CSV duplicate-removal pilot should specify exact-row versus key-based deduplication, header and row-order preservation, and expected output checks.

Use the [enquiry form](https://digicrem.com/growth/enquiry) to prepare a brief. It drafts an email for you to send; it does not automatically transmit a form submission. Never paste passwords, API keys, private customer records, or financial credentials.

## Current availability

The linked product and provider pages are the sources for current terms. DESCO's public billing catalog lists manual prepaid plans; a checkout link is not evidence of a successful purchase or entitlement. ATVSP and x402 are scoped technical evaluation/pilot routes. No independent customer adoption, paying-customer count, or guaranteed results are claimed here.

This repository contains public promotion-hub material and technical guides. It is not the DESCO engine source, a commercial license grant, or a production customer-data repository.

Contact: [DigiCrem](https://digicrem.com/contact.html).
