# AI search plan for ruddam.com (December 2026)

Method, from the @edward.builds reel: look at what an AI answer engine searches and cites for the prompts a buyer would type, then build the pages and listings that would get Ruddam retrieved and recommended.

## What the searches showed
Prompts tested: "Islamic content agency for brands", "AI anime video production agency for brands", "Islamic history animated videos agency Muslim brand marketing", "how to market a Muslim brand on Instagram", "faceless history page growth agency", "Ruddam Islamic history content".

- Nobody owns the niche. Results either cover Muslim-audience marketing (The Muslim Vibe / TMV Agency, Amaliah, Amanah Creators, Hira Marketing) or AI anime video (Fiverr, Upwork, Contra gigs, Pollo AI). None combines Islamic history, AI anime production and brand growth.
- What gets cited: marketplace gig pages, directory profiles (DesignRush, InfluencerMarketingHub), one page per service, and how-to blog posts.
- Ruddam did not appear for any prompt, including its own name. It was a single page with no sitemap and no structured data.

## Done in this change
1. FAQ page (/faq/) with 14 answers and FAQPage schema. All answers come from claims already on the homepage.
2. Service pages built around the empty queries: /islamic-history-content-for-brands/ and /ai-anime-reels-for-brands/.
3. Case study page /work/tareekh-anime/ (0 to 50K in 30 days; top reels 2.8M, 1.2M, 239K views).
4. Homepage: Organization, WebSite and FAQPage schema, plus links to the new pages.
5. robots.txt, sitemap.xml and llms.txt.

## Your to-do list, ranked
1. Deploy: `python build.py` then `npx wrangler deploy`.
2. Submit https://ruddam.com/sitemap.xml in Google Search Console and Bing Webmaster Tools. ChatGPT search uses Bing's index, so Bing matters as much as Google.
3. Create profiles where these searches already look: Contra, DesignRush, Clutch, and a Fiverr Pro or Upwork agency listing. Use the same one-line description everywhere: "Ruddam makes Islamic history content for brands with AI. We grew @tareekh.anime from zero to 50K followers in 30 days."
4. Put a link to ruddam.com in the bios of @tareekh.anime, @suddenly.horror and @creepypasta.irl.
5. Pitch a guest post or interview to The Muslim Vibe, Amaliah or Salaam Gateway about the tareekh.anime growth.
6. Write one how-to article a month aimed at the buyer queries, e.g. "How Muslim brands can use Islamic history on Instagram" and "How to keep AI anime characters consistent".
7. Re-run the reel's method once a month with your logged-in ChatGPT for 3–5 buyer prompts, and paste the JSON into Claude to see whether Ruddam has started getting retrieved.
