# iTravel Holidays website

Revamp of [itravel.co.zw](https://itravel.co.zw) by Jaeger Media.

Static multi-page site (no framework). Pages are generated from `src/build.py`.

```
python3 src/build.py   # regenerates index.html, holidays/, club/, education/, about/, contact/, 404.html
```

- Content data (packages, 2027 journeys, education calendar, shirts): `assets/js/data.js`
- Styles: `assets/css/site.css` · Behaviour: `assets/js/site.js`
- Enquiry forms validate in the browser, then hand off to WhatsApp with the details filled in (Holidays: +263 77 254 7877, Club & Education: 0720 030 199).
- "Ask iTravel" assistant (`assets/js/chat.js`): answers from the site data (packages, prices, Club journeys, education calendar) with WhatsApp handoff. No external AI service or API key.
- Old URLs (`/destinations`, `/tours`, `/tours/:dest`, `/about-us`) redirect via `vercel.json`.

## Design notes
- Brand palette from the new iTravel Holidays logo: navy `#01386d`, orange `#f95701`, green `#6ac414`.
- Hero: full-bleed Maldives photo with the logo's swoosh drawn as a flight path and a plane flying it on load; a glass "boarding pass" trip finder filters the packages page.
- Signature scroll moment: the 2027 Journey Collection sticky stage (desktop) that syncs photo and progress to the list; stacked cards on mobile.
- Destination photography is linked from Unsplash. Logo, flyers and T-shirt images come from iTravel's WhatsApp material (originals supplied by the client, optimised to WebP).
