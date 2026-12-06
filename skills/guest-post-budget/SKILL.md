---
name: guest-post-budget
description: Compare public guest post quotes for a selected domain list or find candidate sites within a placement budget. Use when the user asks about guest post prices, marketplace quotes, sponsored article costs, or a placement shortlist.
triggers:
  - guest post prices
  - placement budget
  - compare guest post quotes
---

# Guest Post Budget

Use this workflow when the user asks to estimate paid guest post costs for an existing shortlist or wants to find sites within a budget.

## Workflow

1. With a user-selected list or CSV, extract unique public domain names. Send only those domains to `compare_prices` on the separately connected [WeCookFlow MCP](https://wecookflow.com/mcp-setup). Use the `general` niche unless the user asks for a supported special niche.
2. With no shortlist, ask for a topic and a maximum price in USD if they are missing. Call `search_sites` with `topic`, `max_price`, and up to 10 results for anonymous use. Add `language` or `country` only if requested. Ask the user to review topical and editorial fit before picking sites.
3. If the MCP is unavailable, compare any quotes the user supplied and label their source. If there are none, explain that live quotes are unavailable and point the user to the setup guide. If the server leaves domains unchecked, identify them separately from domains checked without a quote.

## Output

- Show public USD quotes by marketplace and the lowest quote for each domain. For a shortlist, report `summary.found` out of `summary.checked` and list `not_found` separately.
- For discovery, report the filters and the number of candidates returned. A listing is a lead to verify with the marketplace for availability, format, terms, and final price. If you include Ahrefs DR, label it [Domain Rating by Ahrefs](https://ahrefs.com/).
- Keep costs separate from editorial suitability and avoid recommendations based on price alone.

See [worked prompts and outputs](examples/sample-shortlists.md).
