# robrics.ai

The website for **Robrics** and its product **Vettor**: a static site with one small server function for the contact form. No cookies, no analytics, and nothing loaded from other websites.

| Path | What it is |
|---|---|
| `index.html` | Home page |
| `vettor/` | The product page |
| `solutions/` | Solutions overview, plus `consumer-duty/`, `ai-discovery/`, `ai-agents/`, `provider-watch/`, `ai-risk-map/`, `uk-ai-regulation/` |
| `security/`, `about/` | Security and About pages |
| `contact/` | Contact and pilots page with the enquiry form; `contact/sent/` and `contact/not-sent/` are shown when JavaScript is off |
| `privacy/`, `cookies/`, `terms/`, `accessibility/` | Legal pages |
| `404.html` | Page shown for any address that does not exist |
| `functions/api/contact.js` | Cloudflare Pages Function that checks the form and emails it to Robrics through Resend |
| `tools/build_pages.py` | Writes every page above from one script (shared header, footer and copy) |
| `assets/` | Stylesheet, script (phone menu, back to top, form), self-hosted Outfit fonts, product screens |
| `_headers` | Security headers Cloudflare Pages adds to every page (CSP, HSTS and others) |
| `robots.txt`, `sitemap.xml`, `.well-known/security.txt` | For search engines and security researchers |
| `og.png`, `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png` | Share image and icons |

## Changing a page

Edit the copy in `tools/build_pages.py`, then run from the repository root:

```sh
python3 tools/build_pages.py .
```

Styles live in `assets/css/site.css`, behaviour in `assets/js/site.js`.

## Rules that keep it safe

- No inline `<script>` or `style="…"`: the Content-Security-Policy in `_headers` blocks them.
- Nothing from other websites (fonts, analytics, widgets). If that changes, update `_headers` **and** the privacy and cookie notices.
- The form only posts to this site (`form-action 'self'`). The function checks the origin, required fields and a hidden honeypot field, and stores nothing.
- Never put keys in this repository. The function reads them from Cloudflare settings (below).
- Every animation stops when the visitor's device asks for reduced motion.
- `security.txt` expires on 25 November 2027; renew the date before then.

## Contact form: one-time setup

The form sends each enquiry as an email through [Resend](https://resend.com).

1. Create a Resend account and add the domain `robrics.ai`. Add the DNS records Resend shows (in Cloudflare DNS once the domain is there) and wait until Resend shows the domain as verified.
2. In Resend, create an API key with "Sending access" only.
3. In Cloudflare, open the Pages project → **Settings → Variables and secrets**, and add for **Production**:
   - `RESEND_API_KEY`: the key, as type **Secret**
   - `CONTACT_TO`: the inbox that should receive enquiries, for example `support@robrics.ai`
   - `CONTACT_FROM`: the sender, for example `robrics.ai <website@robrics.ai>`
4. Redeploy (or push any change), then send a test enquiry from the live site.

Until these are set, the form tells visitors it is not working right now and asks them to try again later.

## Preview locally

```sh
python3 -m http.server 8080
```

Then open http://localhost:8080. The contact form needs Cloudflare to run (`npx wrangler pages dev .` runs it locally), and `_headers` only takes effect on Cloudflare.

## Hosting: Cloudflare Pages, domain registered at GoDaddy

1. In Cloudflare, **Workers & Pages → Create → Pages → Connect to Git**, pick this repository.
   Framework preset: *None*. Build command: *empty*. Build output directory: `/`.
2. Add robrics.ai to Cloudflare (**Add a domain**). Cloudflare imports the existing DNS records: check that every email record (MX, TXT for SPF/DKIM/DMARC) is in the list before going on.
3. In GoDaddy, **My Products → robrics.ai → DNS → Nameservers → Change → I'll use my own nameservers**, and enter the two Cloudflare gives you. The domain stays registered at GoDaddy.
4. Once Cloudflare shows the domain as active, in the Pages project open **Custom domains** and add `robrics.ai` and `www.robrics.ai`.
5. Send `www` to the main address: **Rules → Redirect Rules → Redirect from WWW to root** template.
6. Keep **Web Analytics** and **Bot Fight Mode** off, or update the privacy and cookie notices: both add scripts or cookies.

Every push to `main` deploys automatically.

The build script adds a version (`?v=…`) to the stylesheet and script links, taken from their contents, so visitors never get an old cached copy after a change. Always run it after editing `assets/css/site.css` or `assets/js/site.js`.
