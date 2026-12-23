# kualalumpurcondo.com

Static website for Kuala Lumpur apartments for rent.

- **Live:** https://www.kualalumpurcondo.com (Sirv additional domain `kualalumpurcondo.sirv.com` in the jake account, root folder `/kualalumpurcondo`; the bare domain 301-redirects to www via Porkbun URL forwarding)
- **Preview:** https://jake.sirv.com/kualalumpurcondo/index.html
- **Deploy:** push to `main`. GitHub Actions runs `.github/scripts/deploy_sirv.py`, which uploads new or changed files to `/kualalumpurcondo` and deletes files removed from the repo. A manual run uploads everything (and deletes nothing).
- **Media:** photos, floor plans and PDFs live only on Sirv (`/kualalumpurcondo/`) and are not stored in this repo.

## Secrets

`SIRV_CLIENT_ID` and `SIRV_CLIENT_SECRET`: a REST API client from the jake Sirv account.

## Old redirects

The old server used `.htaccess` 301 redirects, which Sirv does not read. Canonical host was the bare domain then; it is now www.

| Old URL | Redirected to |
|---|---|
| `/The-Oasis.html` | `/4-bedroom-kuala-lumpur-apartment-for-rent-27-oasis.html` |
| `/The-Reach.html` | `/3-bedroom-kuala-lumpur-apartment-for-rent-31-reach.html` |
| `/The-Skyline.html` | `/4-bedroom-kuala-lumpur-apartment-for-rent-14-skyline.html` |
| `/The-Towers.html` | `/3-bedroom-kuala-lumpur-apartment-for-rent-31-reach.html` |
| `/The-Treetops.html` | `/4-bedroom-kuala-lumpur-apartment-for-rent-27-oasis.html` |
| `/The-View.html` | `/3-bedroom-kuala-lumpur-apartment-for-rent-31-reach.html` |
| `/The-Vogue.html` | `/3-bedroom-kuala-lumpur-apartment-for-rent-15-vogue.html` |
| `/about` | `/about.html` |
| `/apartments` | `/properties.html` |
| `/book` | `/contact.html` |
| `/chat` | `/contact.html` |
| `/contact-us` | `/contact.html` |
| `/contact` | `/contact.html` |
| `/facilities/` | `/properties.html` |
| `/facilities` | `/properties.html` |
| `/kuala-lumpur-villas` | `/kuala-lumpur-villas.html` |
| `/location` | `/location.html` |
| `/marker/three-little-birds-coffee/map-coffee` | `/location.html` |
| `/pricing` | `/pricing.html` |
| `/privacy-policy` | `/privacy.html` |
| `/properties/feed` | `/properties.html` |
| `/properties` | `/properties.html` |
| `/property/feed` | `/properties.html` |
| `/property/the-oasis` | `/4-bedroom-kuala-lumpur-apartment-for-rent-27-oasis.html` |
| `/property/the-reach` | `/3-bedroom-kuala-lumpur-apartment-for-rent-31-reach.html` |
| `/property/the-skyline` | `/4-bedroom-kuala-lumpur-apartment-for-rent-14-skyline.html` |
| `/property/the-towers` | `/3-bedroom-kuala-lumpur-apartment-for-rent-31-reach.html` |
| `/property/the-treetops` | `/4-bedroom-kuala-lumpur-apartment-for-rent-27-oasis.html` |
| `/property/the-view` | `/3-bedroom-kuala-lumpur-apartment-for-rent-31-reach.html` |
| `/property/the-vogue` | `/3-bedroom-kuala-lumpur-apartment-for-rent-15-vogue.html` |
| `/property` | `/properties.html` |
| `/search.php` | `/properties.html` |
| `/terms-of-use` | `/terms.html` |
