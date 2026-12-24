# QuranlyHub full SEO audit, 24 Dec 2026

Method: crawl of all 281 sitemap URLs, internal link status checks, 16 pages in Chromium at 390px and 1440px, server checks via Novamira. Read-only: nothing was changed by this audit.
Skills used: seo-audit, programmatic-seo.

## Theek hai
- 281/281 URLs 200 dete hain. Koi noindex ya ghalat canonical sitemap mein nahi.
- Titles aur descriptions duplicate ya missing nahi. JSON-LD mein 0 parse error.
- Broken internal link 0. Mobile (390px) aur desktop (1440px) test pages par horizontal overflow ya cut table nahi.
- 13 Dec ke audit se behtar: 1440px par "Free Trial" button ab nahi kat raha, menu ke 10+ redirect links ab sirf 3 rah gaye, `.bak` file ab 403 hai.
- HTTPS, www redirect, HSTS theek. 404, search aur author URL theek handle hote hain.

## High
1. `/who-wrote-the-quran/` ka HTML 1.46 MB hai. Post content mein 2 images base64 hain aur Rank Math schema unhe JSON-LD mein bhi daal raha hai (939 KB ka ek block). Mobile LCP 5.5s. Fix: images media library mein upload kar ke normal URL lagana.
2. Templated pages: 67 pages kisi aur page se 50% se zyada milte hain (51 `online-quran-classes-*`, 13 `/locations/`). Sab se kharab: Al Wakrah / Al Rayyan 83%, Serbia / Bosnia 77%, North Macedonia / Kosovo 76%, Lyon / Marseille 74%. Fix: GSC per-page data dekh kar sab se kamzor pages dobara likhna ya merge karna.
3. `wp-content/novamira-sandbox/` mein drafts aur `site-inventory.json` abhi bhi public 200 hain (23 html files). Fix: `.htaccess` se html/json block karna, purani .bak files hatana.
4. 32 pages ko body content se 0 ya 1 internal link milta hai (16 ko bilkul nahi), jaise `/how-to-start-learning-quran/`, `/muslim-prayer-times-bristol/`, `/locations/canada/ontario/`, Dubai aur Pakistan course posts. Naye articles (ikhfa, how long) ko sirf 1 link hai.

## Medium
5. Category archives poora post text dikhate hain (`/category/locations/` 626 KB, 3 H1, mobile LCP 4.2s). Fix: excerpts, ya noindex aur category sitemap hatana.
6. 62 titles 60 characters se lambe (10 pages 70 se bhi).
7. `/contact/` mobile CLS 0.165 (target 0.1 se kam).
8. 3 pages par 2 H1 (`/free-online-tools-quran-memorization-2026/`, `/online-quran-classes-windsor-ontario/`, `/category/locations/`).
9. `/author/quranlyhub/` 182 pages se link hai aur home par 301 hota hai (Rank Math). Author link ko About page par lagana. `/courses/hifz/` aur `/online-quran-classes-uae/` ka 1-1 purana link.
10. Homepage schema mein Organization / EducationalOrganization nahi.
11. Uncached page ka response median 2.2s, cached 0.3s. Note: is crawl mein zyada cache miss isliye bhi hain ke aaj maine kai dafa LiteSpeed purge kiya.

## Low
12. 15 images bina alt (13 `/blog/` par), 123 images bina width/height.
13. `readme.html` public hai. 21 active plugins; ghair zaroori review karein.

## USA / trust (pehle ke analysis se, abhi bhi khula)
- `/best-online-quran-classes-usa/` par "5.5 million (Pew)" figure ghalat lagta hai.
- City pages par "for Female [City]" jaisi headings.
- Teacher profiles aur asli reviews page content mein nahi.

## Jo naapa nahi gaya
Core Web Vitals field data, GSC coverage/performance ka taaza data (aakhri export 13 Dec), Rich Results Test, backlinks, keyword rankings. LCP/CLS single lab run hain; GTM, Trustpilot aur Hostinger scripts block the.

## Fixes applied 24 Dec (owner approved)
1. `/who-wrote-the-quran/`: 2 base64 images moved to the media library. HTML 1.46 MB -> 174 KB, 0 JSON-LD errors. Backup: post meta `_qh_backup_b64_20261224` (post 2375).
2. `wp-content/novamira-sandbox/.htaccess` added (deny all web access). site-inventory.json, drafts and PHP now 403; site still loads. Undo: delete the .htaccess. Backup files were not deleted.
3. Internal links (`p.qh-related`) added on 14 pages/posts. Backups: post meta `_qh_backup_links_20261224`.
4. New `novamira-sandbox/qh-category-excerpts.php`: category archives show a short description and a "Read:" link. `/category/locations/` 626 KB -> 164 KB, one H1. Undo: delete the file.
