# QuranlyHub full-site audit, 13 Dec 2026

Method: crawl of all 266 sitemap URLs (page-sitemap 79, post-sitemap 177, category-sitemap 10) with Python; real Chromium (Playwright) rendering of 16 template pages at 1440px and 390px (screenshots, CLS/LCP, overflow, broken images); server-side checks through Novamira (PHP, plugins, snippets, files); GSC export of the last 28 days (13 Dec) and the 1-7 Dec vs 3-9 Nov comparison.
Skills used: `seo-audit`, `site-architecture`-style crawl checks, `schema` (JSON-LD detection from static HTML, see limits), `link-building` rules for anything outreach related.
Nothing on the live site was changed by this audit.

## Not measured (be careful with these)
- Core Web Vitals field data (CrUX/PageSpeed), Search Console coverage and crawl stats, Google Rich Results Test. No access from this session.
- GTM, Trustpilot and Hostinger scripts were blocked in the test browser, so real-visitor load is somewhat heavier than the lab numbers below.
- LCP/CLS below are single lab runs on one machine; CLS in particular varied between runs.

## What is healthy (verified)
- 266/266 URLs return 200, no noindex in sitemap, every page has a self-canonical, title, meta description, H1 (3 exceptions below), viewport, og:image.
- No duplicate titles, descriptions or H1s. No page under 500 words (median 3,371).
- HTTPS everywhere, www redirects to non-www, HSTS and other security headers present, 404 page returns 404 with noindex, `/?s=` is noindex, upper-case URL canonicalises to lower-case, XML sitemap and robots.txt are valid, `wp-json/wp/v2/users` is 403, xmlrpc is 405.
- JSON-LD is in the static HTML on every page (BreadcrumbList 265, FAQPage 255, BlogPosting 176).
- Pricing page, course cards and home hero look clean on desktop and mobile.

## Priority fixes
### High
1. **Header "Book Free Trial" button is cut off at 1280, 1366, 1440 and 1536px** (right edge 1497px at a 1440px screen). Fine at 1600px and above. A WPCode snippet "QH header Trustpilot width fix" (post 3560) exists but is still a Draft. Test in a real browser with Trustpilot loaded, then publish or fix the CSS in the nav file.
2. **Every page links to 10+ old redirecting URLs from the menu.** Source found: `wp-content/novamira-sandbox/quranlyhub-navigation.php`, lines ~101-111 (Washington DC, Philadelphia, Atlanta, Dallas-Fort Worth, Minneapolis, Boston, Bay Area, Columbus, Orlando, Denver and similar). They 301 to `/locations/usa/{city}/`. Also `/online-quran-classes-uae/` and `/courses/hifz/`. Update to final URLs. This also closes the Atlanta/DC "alternate canonical" signal.
3. **Cold-cache TTFB is slow: median 2.11s, up to 3.4s** (235 of 266 URLs were cache misses when crawled). Cached pages answer in 0.1-0.5s. Googlebot visiting rarely-crawled pages hits the slow path. Fix: warm the LiteSpeed cache after purges, enable object cache if Hostinger plan allows, trim plugins (below), cut HTML size (home 291KB, UK page 271KB).
4. **Template content across the 78 `/online-quran-classes-{place}/` pages**: average overlap with their closest sibling 50% (6-word phrase overlap). Worst: Al Rayyan/Al Wakrah 0.83, Bosnia/Serbia 0.77, Kosovo/North Macedonia 0.76, Lyon/Marseille 0.75, Melbourne/Sydney 0.71, Ontario/Toronto 0.65. 69 of 255 pages share over half their phrases with another page. Shared pricing/FAQ blocks inflate this, but it conflicts with the no-templated-content rule and fits the "crawled, not indexed" and position 30-90 picture. Do not delete or redirect yet; rewrite or merge the weakest after GSC per-page data.
5. **Category archives are indexable, in the sitemap, and print full post text** (Locations: 37,105 words, 624KB HTML, 91,658px tall page; Learn Quran 16,954 words). They duplicate posts almost 1:1 and `category/locations` has 3 H1s. Switch archives to excerpts, or noindex them and drop the category sitemap.

### Medium
6. **Tables overflow the screen on mobile**: my new article `/how-to-find-online-quran-classes-for-kids/` (third column cut off), `/who-wrote-the-quran/`, country pages (`qh-price-table`), category pages. Wrap tables in `overflow-x:auto`.
7. **CLS**: `/blog/` 0.303 (poor), `/how-to-sound-better-when-reading-the-quran/` 0.178 desktop (did not repeat on a second run), `/online-quran-classes-dammam/` mobile 0.13. 117 images lack width/height.
8. **LCP over 2.5s in lab**: `/how-to-sound-better...` desktop 2.98s, `/online-quran-classes-cost/` mobile 3.1s, country page mobile 2.6s. On pricing and country pages the LCP image carries the LiteSpeed lazy-load class; the first image should not be lazy.
9. **Oversized images**: home/UK/kids course cards are 1400-1536px wide but shown at about 370px (6 images, 115-170KB each). Header logo is a 1600px PNG shown at 240px.
10. **Titles**: 63 of 266 are over 60 characters (UK city pages up to 93: "Online Quran Classes for Kids in Huddersfield & Dewsbury - Quran Classes Near Me - QuranlyHub"). 8 under 30 (category pages, Terms). Descriptions are fine.
11. **Multiple H1**: `/online-quran-classes-windsor-ontario/` and `/free-online-tools-quran-memorization-2026/` repeat the same H1 twice; `category/locations`.
12. **Alt text missing**: 15 images, 13 of them on `/blog/`, one each on Oman and Singapore pages.
13. **Public `wp-content/novamira-sandbox/`**: 77 files (10MB), 22 backup copies of PHP, draft article HTML (e.g. `uk-near-me-content.html`), `site-inventory.json` all return 200. Only `export/` is 403. A scan found no credentials, but source code and drafts are exposed and could be crawled as duplicate content. Block with `.htaccess`, delete the `.bak` files. `readme.html` also exposes the WordPress version.
14. **Site depends on sandbox PHP files** for header, footer, motion, security headers and schema (`quranlyhub-navigation.php` is 57KB with 22 backups). If the sandbox plugin is disabled, nav and schema disappear. Move into a proper plugin.
15. **21 active plugins**, several unrelated to a Quran academy: ai, ai-provider-for-anthropic, vibe-ai, wdesignkit, wsp-mcp-ai-agents-connector, hostinger-ai-assistant, hostinger-reach, hostinger-easy-onboarding, mailchimp-for-wp, backwpup, pojo-accessibility, mcp-adapter. Review each; every active plugin adds work to the 2-3s cold request.
16. **Internal link structure**: median 319 internal links per page, almost all from the menu/drawer/footer. Pages outside the menu have very few inbound links: `/locations/canada/ontario/` 0, `/online-quran-classes-for-toddlers/` 0, `/how-to-start-learning-quran/` 2, `/muslim-prayer-times-bristol/` 2, new posts 4. Add contextual links from related content.

### Low
17. Homepage JSON-LD has WebSite, WebPage, FAQPage but **no Organization/EducationalOrganization** (Organization appears on 59 pages, LocalBusiness on 17). Add one on the home page with logo, contact and sameAs. FAQPage no longer earns Google rich results, it is only semantic.
18. Hero image has a cropped, baked-in "Quranly Hub" text at the top left. Header logo PNG has a visible rectangle (its background does not match the header teal).
19. `llms.txt` is auto-generated: truncated excerpts, HTML entities (`[&hellip;]`), generic tagline. Worth curating.
20. `Trustpilot` shows as a plain text link under the hero CTA when the widget has not loaded. Check in a real browser for layout shift.

## From the GSC export (28 days to 13 Dec)
- 203 clicks, 11,960 impressions. 42 clicks came from the hiring page, now noindex, so the real base is about 160 clicks.
- High impression, no click, position 8-20: `/best-quran-tafseer-guide/` (373 imp, pos 8.2), `/how-many-pages-in-the-quran/` (330, pos 8.3, 0 clicks), `/glossary/sabaq-sabqi-manzil/` (244, pos 7.3, 0 clicks), `/locations/uk/birmingham/` (154), `/locations/usa/chicago/` (282, pos 14). Title/description rewrite is the cheapest first test.
- 1-7 Dec vs 3-9 Nov: impressions 1,210 to 3,510, clicks 33 to 42. No sign of a core-update drop. Numbers too small to be conclusive.
