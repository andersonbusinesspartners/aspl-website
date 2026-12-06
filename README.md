# Arkansas Society of Professional Lobbyists website

Static HTML/CSS site for arklobbyists.org. No build step, no database.

- Pages: `index.html`, `guidelines.html`, `directory.html`, `links.html`, `join.html`, `404.html`
- Styles: `css/site.css` · PayPal dues buttons: `js/pay.js` · Images: `img/`
- `tools/build.py` regenerates the pages from the content in it (`python3 tools/build.py`). Edit content there (officers, board, links, prices), then rebuild.

## Hosting
- **Netlify preview:** connect this repo, publish directory `.` (see `netlify.toml`). `_redirects` handles old page addresses.
- **GoDaddy (production):** upload everything except `tools/`, `netlify.toml`, `_redirects` and this README to `public_html`. `.htaccess` handles redirects. Keep `ASPLMemberApplication.pdf` on the server. After SSL is on, uncomment the HTTPS lines in `.htaccess`.
