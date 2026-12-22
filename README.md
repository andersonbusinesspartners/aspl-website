# Arkansas Society of Professional Lobbyists website

Static HTML/CSS site for arklobbyists.org, hosted on Netlify. No build step, no database.

- Pages: `index.html`, `guidelines.html`, `directory.html`, `links.html`, `join.html`, `404.html`
- Styles: `css/site.css` · PayPal dues buttons: `js/pay.js` · Images: `img/`
- Membership application: `ASPLMemberApplication.pdf` (linked from the Join page)
- `tools/build.py` regenerates the pages from the content in it (`python3 tools/build.py`). Edit content there (officers, board, links, prices), then rebuild and commit. Netlify deploys every push to `main`.

## Netlify
- Publish directory `.`, no build command (see `netlify.toml`).
- `_redirects` sends the old RapidWeaver addresses (`/styled/`, `/styled-2/` ...) to the new pages.
- HTTPS is automatic once the custom domain is verified.

## DNS (domain registered at GoDaddy)
- `@` A record -> `75.2.60.5` (Netlify load balancer). Remove the old `@` A/AAAA records that point at GoDaddy hosting.
- `www` CNAME -> the site's `*.netlify.app` name.
- Leave MX, TXT and any other email records alone.
