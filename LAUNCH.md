# Taking the Ruddam site live

**Live at https://ruddam.com** (Cloudflare Workers, project `ruddam`; also https://ruddam.ruddam.workers.dev).
To publish changes: run `python build.py`, then `npx wrangler deploy` in this folder (uses `wrangler.jsonc`).
ruddam.com is registered at Porkbun, with nameservers pointed at Cloudflare (audrey / bjorn.ns.cloudflare.com).

## Before you upload
1. `CONFIG` (bottom of `index.html`) is already filled in: WhatsApp +91 93531 14399, email ruddam.co@gmail.com, and the reel view counts (`reelViews`). Update the view counts there whenever they grow.
2. If you changed or added any image in `assets/`, run:
   ```
   python build.py
   ```
   This re-optimises the images and rebuilds the `dist/` folder.
3. Image sharpness is capped by the files in `assets/` (backgrounds are 2000px wide today). For crisper scenes on big screens, upscale them (e.g. Freepik / Magnific to 4K, cut-outs 2x) and drop them in with the same names. The build makes the full-quality size from whatever resolution you give it.

## Upload
Upload **only the `dist/` folder**. It holds everything the site needs, about 9 MB in three image sizes; each visitor downloads only the size that fits their screen.

- **Netlify:** app.netlify.com → Add new site → Deploy manually → drag the `dist` folder in.
- **Cloudflare Pages:** Workers & Pages → Create → Pages → Upload assets → choose `dist`.
- **Vercel:** `npx vercel dist`

Then connect your domain in the host's settings.

## After it's live
- In `index.html`, change `og:image` to the full link, e.g. `https://yourdomain.com/img/og.jpg`. Then run `python build.py` and upload again. This makes link previews show the image on WhatsApp, Instagram and LinkedIn. (The build moves the share image and favicons to the top of `dist/`, e.g. `yourdomain.com/og.jpg`, and fixes the link for you.)
- Every other image, font and script in `dist/` gets a fingerprint in its name (e.g. `scene-l.ac447e84.webp`). That lets browsers keep them cached for a year; after you change an image and rebuild, its name changes so visitors get the new one straight away. Always upload the whole `dist/` folder, never single files.
- Preview lite mode on any device by adding `?lite` to the address, e.g. `yourdomain.com/?lite`.

## SEO pages
`pages/` holds the extra pages (/faq/, /islamic-history-content-for-brands/, /ai-anime-reels-for-brands/, /work/tareekh-anime/). They share `pages/_partials/` (CSS, header, footer, call to action). `seo/` holds robots.txt, sitemap.xml and llms.txt. `build.py` copies all of these into `dist/`. When you add a page, also add it to `seo/sitemap.xml`. The ranked to-do list is in `SEO-PLAN.md`.

## What's in this folder
| Folder | Used by the live site? |
|---|---|
| `dist/` | **Yes. This is what you upload** |
| `index.html`, `img/`, `fonts/`, `js/` | Yes (copied into dist/) |
| `assets/` | Source artwork. build.py turns it into `img/` |
| `assets/originals/`, `assets/anchors/` | No (your raw generations) |
| `versions/` | No (saved snapshots v1–v13) |
| `build.py` | No (the build tool) |
