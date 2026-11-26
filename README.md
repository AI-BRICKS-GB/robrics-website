# robrics.ai

The website for **Vettor by Robrics**: a plain static site with no build step, no server code, no cookies and nothing loaded from other websites.

| Path | What it is |
|---|---|
| `index.html` | Home page |
| `privacy/`, `terms/` | Privacy notice and website terms |
| `404.html` | Page shown for any address that does not exist |
| `assets/` | Stylesheet, script (phone menu, back-to-top), self-hosted Public Sans fonts, product screens |
| `_headers` | Security headers Cloudflare Pages adds to every response (CSP, HSTS and others) |
| `robots.txt`, `sitemap.xml`, `.well-known/security.txt` | For search engines and security researchers |
| `og.png`, `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png` | Share image and icons |

## Rules that keep it safe

- No inline `<script>` or `style="…"`: the Content-Security-Policy in `_headers` blocks them. Put styles in `assets/css/site.css`, behaviour in `assets/js/site.js`.
- Nothing from other websites (fonts, analytics, widgets). If that changes, update `_headers` **and** the privacy notice.
- Product screens are captured at 2x from the Vettor demo data and saved as lossless WebP, with a 1x version for phones.
- `security.txt` expires on 25 November 2027; renew the date before then.

## Preview locally

```sh
python3 -m http.server 8080
```

Then open http://localhost:8080. (The `_headers` file only takes effect on Cloudflare.)

## Hosting: Cloudflare Pages, domain registered at GoDaddy

1. In Cloudflare, **Workers & Pages → Create → Pages → Connect to Git**, pick this repository.
   Framework preset: *None*. Build command: *empty*. Build output directory: `/`.
2. Add robrics.ai to Cloudflare (**Add a domain**). Cloudflare imports the existing DNS records: check that every email record (MX, TXT for SPF/DKIM/DMARC) is in the list before going on.
3. In GoDaddy, **My Products → robrics.ai → DNS → Nameservers → Change → I'll use my own nameservers**, and enter the two Cloudflare gives you. The domain stays registered at GoDaddy.
4. Once Cloudflare shows the domain as active, in the Pages project open **Custom domains** and add `robrics.ai` and `www.robrics.ai`.
5. Send `www` to the main address: **Rules → Redirect Rules → Redirect from WWW to root** template.
6. Keep **Web Analytics** and **Bot Fight Mode** off, or update the privacy notice: both add scripts or cookies.

Every push to `main` deploys automatically.
