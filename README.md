# cassastrategy.com

Static site for Cassa Strategy, rebuilt from the Squarespace site on 2026-12-09.
Plain HTML, one stylesheet, one script. No build step.

## Layout
- `index.html`, `about.html`, `our-services.html`, `work-with-me.html`, `work.html`, `faq-1.html`, `contact.html`, `privacy-policy.html`
- `work/` holds the four case studies
- `home.html` redirects `/home` to `/`
- `assets/css/site.css` is all shared styling; each page also carries its own grid layout in a `<style>` block in the head
- `assets/js/site.js` runs the mobile menu and the Cal.com booking popup
- `assets/img/` holds every image

## Editing
Edit the HTML directly. Page links are relative (`about`, `../about`) so the site works both on the GitHub preview URL and on the real domain.

## Preview locally
    python3 serve.py 8772
Then open http://localhost:8772

## Booking and contact
- Cal.com inline calendars: `work-with-me.html` (intro call, office hours) and `contact.html` (intro call)
- "Book a Call" buttons open the intro call as a popup and fall back to `/work-with-me#intro-call`
- There is no contact form. Contact is email plus booking.

## Tracking
GA4 `G-PEVC4NHVYB` is in the head of every page.

## Going live
Add a `CNAME` file containing `www.cassastrategy.com`, set the custom domain in the repo's Pages settings, then point the domain's root and `www` DNS records at GitHub Pages. Do not touch the `dashboard` CNAME or the MX records.
