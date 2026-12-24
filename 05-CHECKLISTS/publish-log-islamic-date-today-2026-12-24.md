# Islamic Date Today page (published 2026-12-24)

- URL: https://quranlyhub.com/islamic-date-today/ (page 4518). Target keyword: "islamic date today" (owner reports difficulty 1; not verified here).
- Code: `wp-content/novamira-sandbox/qh-islamic-date.php` (shortcodes `qh_islamic_date`, `qh_islamic_date_inline`, `qh_islamic_events`; dynamic Rank Math title and description; LiteSpeed TTL 600s). To remove: delete that file and the page.
- Date source: ICU Umm al-Qura. Server renders Makkah time; the browser re-renders for the visitor's device date, with a -1/0/+1 moon sighting setting and a date converter.
- Upcoming events list is computed from the same calendar (1 Ramadan 2027 = 8 February, expected).
- Link added from post 4514. Backup: post meta `_qh_backup_content_20261224`.
- Verified: 200, index, self canonical, one H1, 2 ld+json valid, in page-sitemap, mobile 390px no overflow, converter and adjustment work, no JS errors.
