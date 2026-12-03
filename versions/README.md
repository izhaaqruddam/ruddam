# Saved versions

Each folder is a full snapshot of the landing page. Open `versions/vN/index.html`
(through the local server: http://localhost:5173/versions/vN/) to view it.
All versions share the images in `/assets`.

To restore a version, copy its `index.html` back to the project root and change
`"../../assets/` back to `"assets/`.

| Version | Date | What changed |
|---|---|---|
| v1 | 2026-12-01 | First draft: starfield intro, figure chapters, simple fade-in animations |
| v2 | 2026-12-01 | Rebuilt motion to match Shopify Editions: drawn loader, painted hero with drifting figures, portal dissolve into starfield, torn-paper reveals, zoom-out chapter scenes, floating cards, smooth scroll |
| v3 | 2026-12-01 | New order: Proof, Portfolio, Storytelling, Process (now holds the 3 reels), Growth, Contact. Removed Production and Brand. Contact rebuilt as its own hero with giant title, drawn geometry and big contact cards |
| v4 | 2026-12-01 | Ruddam branding: real logo in top bar, side menu, loader frame and favicon; removed "Tareekh Edition" naming; footer is now just logo + name + Contact us (opens Instagram) |
| v5 | 2026-12-01 | First real artwork: painted hero landscape (assets/hero/scene.jpg) and painted cosmos inside the portal (assets/hero/cosmos.jpg). Character anchors saved to assets/anchors |
| v6 | 2026-12-01 | Layered 3D depth with all generated art: painted plates zoom out from a focal point, cut-out figures slide in, props drift and spin (gears spin, lantern swings), mouse parallax, hero figures and props over the painted landscape, 50K Salahuddin at his laptop, paper texture on cream sections. Al-Jazari figure still pending (appears automatically at assets/process/figure.png) |
| v7 | 2026-12-01 | Added spinning astrolabe rings (armillary sphere) above the 50K title |
| v8 | 2026-12-01 | Al-Jazari filming the elephant clock added to Process. All planned artwork now in place |
| v9 | 2026-12-01 | Only one logo visible at a time: top-bar logo fades out when the side menu (with its own logo) appears |
| v10 | 2026-12-01 | New Process workshop background (elephant clock on the left); zoom now starts on the elephant. Note: v1–v9 now also show this new background since images are shared; the old one is kept at assets/originals/process-bg-old.webp |
| v11 | 2026-12-01 | Contact fixes: "history." no longer clipped, Salahuddin stays planted on the bottom edge, footer is just the Contact us button |
| v12 | 2026-12-01 | Legibility: soft shadows on big titles and serif lines, plus a darker glow behind the bottom-left text area of each scene |
| v13 | 2026-12-01 | Launch optimisation: WebP images in desktop/phone sizes (17 MB -> 2.1 MB), per-section lazy loading, self-hosted fonts + smooth scroll, lite mode for slow/old devices (?lite to preview), portal canvas pauses off-screen, share preview + favicons, build.py + dist/ upload folder |
| v14 | 2026-12-01 | WhatsApp booking link + email card; reel cards in Process with Instagram covers, views (2.8M / 1.2M / 239K), likes & comments, captions, linked to the reels; lite mode now only for 2G / Data Saver / 1 GB phones / reduce-motion; loader now covers hero props |
| v15 | 2026-12-01 | Smoother on low-end phones: shadows no longer redrawn every frame, Chapter One burn-in uses a fading glow copy instead of a live blur, paper grain is a 14 KB image tile, no frosted-glass blur on phones, off-screen scenes release GPU memory. Scroll now "lands" on each scene (slows near it, glides in when you stop close). build.py fingerprints file names so images can be cached forever |
| v16 | 2026-12-01 | Stronger scroll landing: leaving a scene takes about 4x the scroll (was 2.3x), and stopping within 0.6 of a screen glides into it (was 0.4) |
| v17 | 2026-12-01 | Sharper images: full-HD+ screens get full-resolution, near-lossless art (new -x size); normal desktop size re-encoded at higher quality; paper texture no longer stretched. Phones unchanged |
| v18 | 2026-12-01 | Tab icon: real favicon.ico with the Ruddam logo (replaces the cached Porkbun icon); deployed to ruddam.com with v15–v17 changes |
| v19 | 2026-12-02 | Smooth scrolling rebuilt: wheel/trackpad now moves the page at a constant rate (no more "heavy" zones near scenes), no auto-snapping after phone flicks, and only a short soft glide when you stop just short of a scene. Animation code reads all positions before writing styles, so frames no longer force repeated re-layouts |
| v20 | 2026-12-02 | Drop capitals (first letter of headings and serif lines) now use a calligraphic script, Pinyon Script (capitals only, 12 KB, self-hosted), instead of a big italic serif that collided with the next letter. The script's flourish now sweeps under the following letter by design |
| v21 | 2026-12-02 | Narrow screens (under 900px) only: character cut-outs stay whole and inside the frame (no cropping at the right edge), sized to the screen, and Salahuddin on Contact is solid instead of 35% see-through. Desktop unchanged |
| v22 | 2026-12-02 | Narrow screens only: Contact block no longer rises under the logo; it starts below the top bar, the three contact cards stay side by side on tablets / narrow windows (stack only under 600px), and are tighter on short phones. Desktop unchanged |
| v23 | 2026-12-02 | Removed the black bottom bar (with the "Contact us" pill) under the Contact section; the page now ends on the Contact scene |
| v24 | 2026-12-02 | Portfolio cards are now real Instagram profile cards: avatar, handle, page name, follower count (50K / 72K / 109K / 37K) and post count, Instagram logo, and a 3x2 grid of each page's latest reel covers (img/ig/). Counts are typed in by hand, so update them in index.html as pages grow |
| v25 | 2026-12-02 | "Book a call" / "Book a strategy call" buttons now open the Google Calendar booking page (calendar.app.google/er83Ut8pmMGtLiTD6) instead of WhatsApp; phone number removed from the site |
| v26 | 2026-12-02 | "Book a call" buttons open a Cal.com booking popup on top of the page (cal.com/ruddam-c0erzq/30min, dark theme, gold accents); set via CONFIG.calLink. Google Calendar link kept as fallback when calLink is empty |
| v27 | 2026-12-02 | Gold "Book a call" banner slides in across the top once visitors scroll past the opening screen and stays until the Contact section; the whole banner opens the Cal.com popup. Top bar and side menu move down under it, and the top bar's own Book a call pill hides while it shows. Shorter text on phones |
| v28 | 2026-12-02 | Top bar turns into a solid strip (dark, or paper-coloured on light sections) as soon as the page scrolls, so the logo sits inside it instead of over the text. Removed the @cryptic.past card; the portfolio fan is now three cards (tareekh.anime, suddenly.horror, creepypasta.irl) and the heading reads "A playbook, run three times" |
| v29 | 2026-12-02 | One bar instead of two: while the gold banner shows it is the top bar, with the logo on the left, the offer in the middle and See our work + Book a call on the right; the dark top bar slides away. Phones show the logo icon, "Free 30-min call" and the button |
| v30 | 2026-12-02 | Intro autoplay: 1.5 s after the opening animation, if the visitor has not scrolled, the page glides on its own (2.4 s) from the black opening screen to the painted scene with the Ruddam card (logo, line, menu) and stops there. Any wheel, touch, click or key press stops it and hands control back |
| v31 | 2026-12-03 | Desktop: the Ruddam logo now sits in the gold top bar too (it used to hide there because the side menu showed it); the side menu's own logo fades out while the gold bar is showing |
