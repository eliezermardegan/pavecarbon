# PaveCarbon website

Static, bilingual (English and Brazilian Portuguese) website for **PaveCarbon**, an initiative of Hub Carbon Limited.
Hosted on GitHub Pages at <https://www.pavecarbon.com>. No build step is needed to publish.

## Structure

| Path | What it is |
| --- | --- |
| `index.html`, `pages/*.html` | English pages |
| `pt/index.html`, `pt/pages/*.html` | Portuguese (pt-BR) pages |
| `css/style.css`, `js/main.js` | Styles and the mobile menu |
| `assets/` | Logos (SVG, text converted to outlines), mark and social-sharing image |
| `favicon.*`, `apple-touch-icon.png` | Icons |
| `CNAME`, `.nojekyll`, `robots.txt`, `sitemap.xml`, `404.html` | Hosting and SEO files |
| `tools/build_site.py` | Optional generator that writes every page from one content file |
| `scripts/validate-site.py` | Offline checks (links, titles, language peers, sitemap, assets) |
| `docs/OPEN-DECISIONS.md` | What the owner must confirm before publishing |

## Editing

Pick one way and stay with it:

1. **Generator (recommended, keeps EN and PT in step).** Edit the content in `tools/build_site.py`, run `python3 tools/build_site.py`, then `python3 scripts/validate-site.py`, and commit the changed files.
2. **By hand.** Edit the HTML files directly and do not run the generator again, or it will overwrite your edits.

## Publishing on GitHub Pages

1. Upload the contents of this folder to the root of the `main` branch of `eliezermardegan/pavecarbon`.
2. In the repository, open **Settings → Pages**. Under *Build and deployment*, choose **Deploy from a branch**, branch `main`, folder `/ (root)`.
3. Under **Custom domain**, enter `www.pavecarbon.com` and save. The `CNAME` file already contains it.
4. At your domain registrar, add DNS records:
   - `CNAME` for `www` pointing to `eliezermardegan.github.io`
   - For the bare domain `pavecarbon.com`, four `A` records pointing to GitHub Pages: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` (confirm these against GitHub's current Pages documentation before applying).
5. When GitHub shows the DNS check as successful, tick **Enforce HTTPS**. Certificates can take up to an hour.
6. Recommended: verify the domain under your GitHub account (**Settings → Pages → Add a domain**), which prevents others from claiming it.

Until the custom domain is live, the site can be previewed at `https://eliezermardegan.github.io/pavecarbon/`. All internal links are relative, so it works at either address.

## Privacy by design

The site uses no cookies, analytics or forms, so no consent banner is needed. If analytics or a form is added later, update `pages/privacy.html` and add a consent mechanism first.
