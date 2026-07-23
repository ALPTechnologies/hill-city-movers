# Hill City Movers — Website

Static marketing site for **Hill City Movers**, a locally owned moving company in Lynchburg, VA.

- **Phone:** (434) 221-3352 · **Email:** Cam7804682@icloud.com
- **Facebook:** https://www.facebook.com/people/Hill-City-Movers/61590689221540/

## Stack

Plain HTML/CSS/JS — no build step required. Deep-green + lime design system, Plus Jakarta Sans, fully responsive.

```
index.html            homepage
css/styles.css        all styles
js/main.js            nav, scroll reveal, misc
assets/               logo (transparent PNG), favicon, real job photo
services/<slug>/      4 SEO service pages
locations/<slug>/     12 SEO location pages
sitemap.xml           generated
robots.txt            generated
build_seo_pages.py    regenerates the SEO pages + sitemap (python3 build_seo_pages.py)
```

## Local preview

```sh
python3 -m http.server 4186
```

## Launch checklist

- [ ] **Domain:** `hillcitymovers.com` is TAKEN (parked Squarespace) by a different Lynchburg company of the same name (registered ® logo, page created 2023). Consider `hillcitymoversva.com`, `movehillcity.com`, etc. — and consider a name/trademark check before investing in the brand.
- [ ] Update `BASE_URL` in `build_seo_pages.py` + regenerate, and update `sitemap.xml`/`robots.txt` once the final domain is live.
- [ ] **Quote form:** posts via formsubmit.co to Cam7804682@icloud.com. The first submission triggers a FormSubmit activation email — click it once to go live. Swap in a business email when one exists.
- [ ] Add Google Business Profile + start collecting reviews, then add review badges to the hero trust bar.
- [ ] Verify VA DMV household-goods carrier requirements before adding "licensed" claims to the site (intentionally not claimed anywhere).
