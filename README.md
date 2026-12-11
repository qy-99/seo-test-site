# Breeze Aircon (Demo) — SEO test site

A fictional Singapore aircon business used to test SEO Command Centre. Not a real business:
every page says so. Served by GitHub Pages from `docs/`.

Rebuild after changing `build.py` (use the live address so canonicals and the sitemap match):

```
python build.py https://USER.github.io/seo-test-site
```

## Planted problems (the audit should find these)

- `about.html`: very little text, no meta description, same title as `contact.html`
- `contact.html`: two H1s, "click here" link text, link to a page that does not exist
  (`service-areas.html`), link to `faq.html` (exists)
- `blog/aircon-smell.html`: Article structured data missing `headline`
- `old-promotion.html`: in the sitemap but nothing links to it (orphan), thin content
