# Unparsable structured data fix (2026-12-16)

GSC issue: "Parsing error: Missing ',' or '}'" on /category/tafseer/ and /category/female-teachers/.
Cause: hand-written FAQPage JSON-LD inside blog posts was invalid JSON. Category pages show those posts' content.

Site-wide scan: 281 ld+json blocks in published posts, pages and templates. 6 posts were invalid:
| Post | Slug | Defect | Fix |
|---|---|---|---|
| 633 | learn-quran-adult-never-learned-as-child | unescaped inner quotes | escaped |
| 770 | best-quran-tafseer-guide | unescaped inner quotes ("better") | escaped |
| 806 | online-islamic-courses-for-ladies | unescaped inner quotes | escaped |
| 1002 | best-online-quran-classes-canada | double comma | removed |
| 1015 | weekend-online-quran-classes | <br /> tags inside JSON | removed |
| 1357 | online-tafseer-classes-for-adults-pakistan | missing closing brace | added |
Backup of the previous post_content: post meta `_qh_jsonld_backup_20261216` on each post.
Verified: all 8 URLs (6 posts + 2 category pages) re-fetched fresh, 0 invalid JSON-LD blocks.
Not verified: Google's Rich Results Test and GSC re-validation (owner clicks "Validate fix" in GSC).
