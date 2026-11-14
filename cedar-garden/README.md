# Cedar Garden Restaurant — Website

A static 3-page site with no framework and no server. You can host it on Netlify, Vercel, GitHub Pages or any web host.

| Page | File |
|---|---|
| Home (Now Open for Dine-In hero) | `index.html` |
| Full menu | `menu.html` |
| Our Story, Visit & FAQ | `visit.html` |

## Editing

All business details are set in one place: the `CONFIG` block at the top of `build/build.py`.
Menu items live in `build/menu_data.py`. After you change either file, regenerate the pages:

```bash
python3 cedar-garden/build/build.py
```

### Still to fill in (marked `TODO`)
- `phone_display` / `phone_tel`: the store phone number
- `doordash_url`: the exact DoorDash store link (currently a DoorDash search)
- `instagram_url`: once the account exists (the icon shows now and links nowhere until this is set)
- `hours`: opening hours (until they're added, the site shows "Call for today's hours")
- `site_url`: the real domain (used for canonical links, sitemap and Google structured data)

### Photos
Each green tile marked `PHOTO: …` is a placeholder. To use a real photo, replace the placeholder
`<div class="ph" ...></div>` in `build.py` with `<div class="ph"><img src="assets/your-photo.jpg" alt="Describe the dish"></div>`, then rebuild.

## SEO included
- A keyword-targeted title and meta description on each page (shawarma, lamb chops, kabob, fattoush, Lebanese, Middle Eastern, St. Clair Shores)
- Schema.org `Restaurant` data on every page, `Menu` data on the menu page, and `FAQPage` data on the visit page
- Open Graph and social share image, `sitemap.xml`, `robots.txt`
- Copy that names nearby cities (Grosse Pointe, Roseville, Eastpointe, Harper Woods, Clinton Twp)

After launch, set up a **Google Business Profile** with the same name, address and phone number, then submit `sitemap.xml` in Google Search Console. For local rankings, those two steps count for more than anything else.
