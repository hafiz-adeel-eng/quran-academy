# Buffalo prayer times, Islamic calendar 2027, reusable prayer tool (2026-12-24)

- https://quranlyhub.com/muslim-prayer-times-buffalo/ (page 4519, backup meta `_qh_backup_content_20261224`)
- https://quranlyhub.com/islamic-calendar-2027/ (page 4520). Umm al-Qura (ICU). Static content.
- Tool: `wp-content/novamira-sandbox/qh-buffalo-prayer.php`, shortcode `[qh_prayer_tool city="buffalo"]`.
  Add a city: one line in `qh_pt_cities()`, a page with the shortcode, and post meta `_qh_prayer_city`. The city switcher appears once 2+ city pages are published.
  One tool per page (uses element ids). Keep unique local content on every city page (no name-swap pages).
- Verified: PHP times within 2 minutes of the adhanpy library (ISNA) on 7 dates incl. DST changes; no overflow or clipped cells at 360px and 1366px; tabs, month paging, method and Asr switches work; no JS errors.
- Not verified: against a Buffalo masjid timetable; Print and Share buttons on real devices.

## Arlington, TX added
- https://quranlyhub.com/muslim-prayer-times-arlington-tx/ (tool city key `arlington-tx`). Masjid names come from third-party listings, not verified with the masajid.
- Link added on /locations/usa/dallas-fort-worth/ (page 1241, backup meta `_qh_backup_elementor_20261224`).

## Louisville, KY added
- https://quranlyhub.com/muslim-prayer-times-louisville-ky/ (tool city key `louisville-ky`). Masjid names from third-party listings. Linked from the Islamic date today page.

## Portland, OR added
- https://quranlyhub.com/muslim-prayer-times-portland-or/ (tool city key `portland-or`). Masjid names from third-party listings. Linked from the Islamic date today page.

## Ann Arbor, MI added ("arbor" in the request read as Ann Arbor)
- https://quranlyhub.com/muslim-prayer-times-ann-arbor-mi/ (tool city key `ann-arbor-mi`). Masjid info from third-party listings. Linked from the Islamic date today page.

## Boston, MA added
- https://quranlyhub.com/muslim-prayer-times-boston-ma/ (tool city key `boston-ma`). Link added on /locations/usa/boston/ (backup meta `_qh_backup_elementor_20261224`) and on the Islamic date today page. Masjid names from third-party sources.

## Chicago, IL added
- https://quranlyhub.com/muslim-prayer-times-chicago-il/ (tool city key `chicago-il`). Linked from the Islamic date today page and /locations/usa/chicago/ (if Elementor link added).
