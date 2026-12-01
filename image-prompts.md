# Ruddam website: image prompts (Shopify Editions-style layers)

## 1. How Shopify builds the "semi-3D" look

I opened the Shopify Editions Winter '26 page's files. Every chapter is a small 3D scene animated by scroll, made of flat painted layers stacked at different depths:

| Layer | Shopify example | What it does |
|---|---|---|
| **Background plate** | `Hero-bg-hires`, `Agentic_Bg_windowscene`, `Sidekick_bg_stars` | A painting with **no people**. Sits furthest back, zooms slowly. |
| **Figure cut-out** | `Hero_fg`, `Agentic_fg`, `Sidekick_fg` | The painted person, cut out with a transparent background, floating in front of the plate. Moves faster than the plate, which creates the depth. |
| **Separate moving parts** | `Hero_fg_Heads`, `hand.R`, `sidekick-eyelids` | Heads, hands, eyelids cut out separately so they can move. (Optional for us.) |
| **Modern props** | skateboard, shoes, cap, shirt, coffee cup, laptop | Modern objects **painted in the same oil-paint style**, floating and rotating. This is the joke: Renaissance people with modern stuff. |
| **Spinning ornaments** | `Armillary_Ring` ×5 | Brass rings of an armillary sphere that rotate on their own. |
| **Textures** | `mud_normal`, `texture-src` | Paper grain and painted relief texture. |

Our version uses the same idea: **Islamic historical figures painted like museum oil paintings, each holding one modern content-creator tool** (phone, laptop, cinema camera, microphone). Each section gets a **background plate + figure cut-out + a sheet of props**. I'll animate them at different speeds so they feel 3D.

---

## 2. Rules for every image

1. **Paste the STYLE BLOCK** (below) at the start of every prompt so all images match.
2. **Background plates:** 16:9, as large as your model allows (4K ideal, 2560×1440 minimum). The page zooms into the centre, so the centre must hold up at 2× zoom.
3. **Figures and props:** your model probably can't make transparent PNGs, so each prompt asks for a **flat pure-green (#00FF00) background**. Then remove the background (Freepik background remover, remove.bg, Photoshop) and save as **PNG with transparency**.
4. **Light always comes from the upper left** (warm golden light), with cool blue shadows on the right. This keeps cut-outs matching their plates.
5. **Sensitivities:** none of these figures are prophets or Sahaba. There are no authentic portraits of these men, so every face is an artistic interpretation. Ertuğrul must **not** resemble any TV actor.
6. Save each file with the exact file name listed, into the folder shown.

### STYLE BLOCK (paste at the start of every prompt)

> Museum-quality oil painting in the tradition of 19th-century academic history painting fused with Ottoman and Persian court portraiture. Rich, layered oil glazes with visible confident brushstrokes, soft sfumato edges, subtle canvas texture and a faint craquelure in the varnish. Dramatic chiaroscuro: warm golden key light from the upper left, deep cool blue-violet shadows on the right. Palette of deep lapis blue, emerald green, oxblood red, saffron, ivory and burnished gold leaf accents. Historically grounded clothing, fabrics and architecture from the medieval Islamic world, rendered with jewel-like detail. The mood is grand, cinematic and slightly playful, like a classical masterpiece with one deliberately anachronistic modern object painted in exactly the same oil technique so it looks like it has always belonged in the painting. No text, no letters, no logos, no watermarks, no frames, no signatures.

### Character anchors (reuse these exact descriptions every time a character appears)

**Your anchor images are saved in `assets/anchors/`.** For every figure prompt, **attach that character's anchor image as a reference** and start the prompt with: *"Use the attached image only as a reference for this man's face, beard, age and clothing. Same person, same outfit, new pose and new composition as described below."* The written anchor is a backup, so paste it too.

| Character | Anchor file | Notes |
|---|---|---|
| Salahuddin | `assets/anchors/salahuddin.webp` | Great anchor. |
| Ibn Battuta | `assets/anchors/ibn-battuta.webp` | Two panels side by side. Crop to the **right panel** (clearer face) before using it as a reference. |
| Al-Jazari | `assets/anchors/al-jazari.webp` | The model painted **him twice** (two near-identical men). Crop to the **right-hand man** (with the apron) as the reference, or the model may keep doubling him. |
| Ibn Sina | `assets/anchors/ibn-sina.webp` | Has a fake **signature in the bottom-right corner**. Crop it out before reusing. |
| Ertuğrul | `assets/anchors/ertugrul.webp` | Good. There are extra soldiers in the background, so crop tight to him. |

- **SALAHUDDIN AYYUBI:** a Kurdish Ayyubid sultan around 50 with a lean, dignified face, high cheekbones, a short dark beard streaked with grey at the chin, calm dark eyes and a composed, quietly stern expression. He wears a large ivory turban with gold bands wound around a tall pointed gold cap, a silver mail shirt under a saffron-gold silk robe lined and trimmed in deep green with gold arabesque borders, a brown leather shoulder strap and wide leather belt, and a curved sword in a black scabbard.
- **ERTUĞRUL GHAZI:** a 13th-century Turkic Kayı chieftain around 50 with a weathered, deeply lined face, heavy brow, intense dark eyes and a full dark beard with grey. He wears a tall pointed embroidered felt cap with a thick dark fur brim and two brown-and-white feathers, a crimson kaftan with a brown overcoat covered in gold, red and green Turkic geometric embroidery, leather bracers, a wide leather belt with large silver plaques, a dagger, a recurve bow over his shoulder and a quiver of white-fletched arrows. An original painted face that does **not** resemble any actor.
- **IBN SINA:** a Persian physician-philosopher around 45 with a warm, intelligent face, a neatly trimmed full black beard, kind dark eyes and a slight knowing smile, with ink-stained fingertips. He wears a large white turban with a white scarf draped around his neck and shoulders, a lapis-blue robe with gold-embroidered cuffs and borders over a cream inner robe, and a green silk sash.
- **AL-JAZARI:** a 12th-century Artuqid engineer around 55 with a kind, weathered face, laugh lines, a short grey-flecked beard and a delighted, focused look. He wears a wrapped sand-coloured turban, a brown-and-ochre striped robe with sleeves rolled up over a white undershirt, a worn leather work apron with a front pocket, a brass compass on his belt, and he usually holds drawing dividers.
- **IBN BATTUTA:** a 14th-century Moroccan traveller around 35 with a lean, sun-browned face, a short black beard and bright, curious eyes. He wears a cream wool hooded burnous (hood up) over a deep-blue tunic with a green-and-gold embroidered front panel, a red-and-gold wrapped sash, two crossed leather straps, a brown leather satchel, leather sandals, and carries a wooden walking staff.

---

## 3. Shared textures

### S1: Paper grain texture
**File:** `assets/textures/paper.jpg` · 2048×2048 · square, tileable

> Seamless tileable texture of aged handmade cotton rag paper, warm ivory-cream colour (#E6E2D3), photographed flat under soft even daylight. Fine visible fibres, very subtle mottling and gentle uneven tone, faint deckle-like irregularity, tiny flecks of darker fibre scattered sparsely. No folds, no stains, no writing, no shadows, no vignette, perfectly even lighting edge to edge so it tiles without seams. Ultra-detailed macro photograph, 2048×2048.

### S2: Painted cosmos plate (behind the portal, under the 50K section)
**File:** `assets/hero/cosmos.jpg` · 16:9 · 3840×2160

> [STYLE BLOCK] A vast night sky painted in oil as if by a classical master depicting the heavens. Deep indigo, midnight blue and violet-black space with soft painterly nebula clouds in muted teal, dusty rose and plum, swept in with broad translucent glazes. Hundreds of tiny stars as dabs of thick white impasto, a few larger stars with delicate four-point cross-shaped sparkles, and a fine scattering of burnished gold-leaf specks like a Persian astronomical manuscript. A faint luminous band of the Milky Way crosses diagonally from lower left to upper right. Slightly brighter in the centre, darker at the edges. No planets, no moon, no people, no buildings, no text. Ultra-high resolution, rich deep blacks, subtle canvas texture throughout.

---

## 4. Hero (opening scene)

What happens: a painted landscape. Two figures drift toward each other from left and right, then a portal opens **between their outstretched hands**. Props float in the sky.

### H1: Hero background plate
**File:** `assets/hero/scene.jpg` · 16:9 · 3840×2160 · **no people**

> [STYLE BLOCK] An epic golden-hour landscape painting, wide cinematic panorama with no people in it. The lower third shows rolling Anatolian hills and a lush valley with tall dark cypress trees, olive groves and wild pink and white rose bushes in the foreground corners. In the middle distance, a walled medieval Islamic city on a ridge with several soft domes, slender minarets and warm sandstone walls catching the evening sun. The upper two-thirds is a magnificent sky: towering cumulus clouds lit gold and peach from the left, cool lavender-blue in their shadows, with patches of deep turquoise sky and a thin crescent moon high on the right. Two small white doves fly near the upper centre. The **exact centre of the image is open, luminous sky**, empty of objects, because figures will be placed to the left and right and something will appear in the middle. Leave the far left and far right thirds visually calm (soft hills and clouds) so cut-out figures can stand there. Atmospheric perspective, painterly haze in the distance. No text.

### H2: Ertuğrul cut-out (left figure)
**File:** `assets/hero/left.png` · portrait 2:3 · 2400×3600 · transparent PNG after background removal

> [STYLE BLOCK] Full-body painted figure of ERTUĞRUL GHAZI [paste character anchor], shown leaping through the air from the left side of the picture toward the right, in a dynamic, graceful mid-air pose inspired by Renaissance ceiling frescoes. His body is turned three-quarters toward the right, his right arm stretched far forward and slightly upward with the index finger extended, reaching toward an unseen point (like the famous reaching-hands composition). His left arm trails behind him. The fabric of his crimson kaftan billows and swirls dramatically in the wind, catching gold light along the folds. In his trailing left hand he casually holds a **modern black smartphone**, painted in the same oil technique, its screen glowing softly. His expression is focused and determined. Strong warm light from the upper left, cool shadows on the right side of his body. The complete figure must be visible, head to boots, nothing cropped, with generous empty space around him. **Isolated on a perfectly flat, uniform pure green (#00FF00) background with no shadows, no ground, no gradient**, so it can be cut out cleanly. No text.

### H3: Salahuddin cut-out (right figure)
**File:** `assets/hero/right.png` · portrait 2:3 · 2400×3600 · transparent PNG after background removal

> [STYLE BLOCK] Full-body painted figure of SALAHUDDIN AYYUBI [paste character anchor], shown leaping through the air from the right side of the picture toward the left, mirroring a partner figure. His body is turned three-quarters toward the left, his left arm stretched far forward with fingers gently extended, reaching toward an unseen point in the centre (like the famous reaching-hands composition). His right arm is lifted behind him for balance. His saffron and green silk robes swirl and billow dramatically, with gold embroidery catching the light. Around his neck hang a pair of **modern over-ear headphones**, painted in the same oil technique in brushed silver and black, the joke of the image. His expression is serene and noble. Warm golden key light from the upper left, deep blue-violet shadows on his right side. The complete figure must be visible, head to feet, nothing cropped, with generous empty space around him. **Isolated on a perfectly flat, uniform pure green (#00FF00) background with no shadows, no ground, no gradient.** No text.

### H4: Hero floating props sheet
**File:** `assets/hero/props.png` → cut into `prop-1.png`, `prop-2.png`, `prop-3.png` · 16:9 · 3840×2160

> [STYLE BLOCK] A prop sheet of three separate modern objects, each painted in classical oil-paint technique as if they were still-life subjects in a 17th-century masterpiece, evenly spaced in a horizontal row with lots of empty space between them so each can be cut out individually. Left: a **vintage brass broadcast microphone** with an engraved arabesque pattern on its grille, tilted at a playful angle. Centre: a **wooden film clapperboard**, half open, with blank chalkboard surfaces and black-and-white diagonal stripes on the clapper, tilted and slightly rotating. Right: a **modern smartphone** tumbling in mid-air at an angle, its screen glowing with a soft abstract warm gradient (no interface, no text). Every object has the same warm golden light from the upper left, glossy highlights and cool shadows, as if floating in the sky. **Flat uniform pure green (#00FF00) background, no shadows, no ground, objects not touching each other.** No text, no logos.

---

## 5. Proof (after the portal: the "50K" chapter)

What happens: the painting dissolves into the cosmos (S2). Salahuddin appears on the right, then "50K" rises. In Shopify this is the masked man with a laptop and spinning armillary rings.

### P1: Salahuddin at the laptop (figure cut-out)
**File:** `assets/figures/salahuddin.png` · portrait 3:4 · 3000×4000 · transparent PNG

> [STYLE BLOCK] A majestic three-quarter-length painted portrait of SALAHUDDIN AYYUBI [paste character anchor], seated at a carved walnut writing desk inlaid with mother-of-pearl geometric star patterns. He is turned three-quarters to the left, looking calmly and confidently straight at the viewer with a hint of a knowing smile. His hands rest on the keys of an **open modern silver laptop** on the desk, painted in the same oil technique, the screen facing away from us with a soft glow lighting his hands and the underside of his face. Beside the laptop sits a small brass astrolabe. His saffron-and-green robe has heavy folds with gold embroidery catching the light. Lighting: strong golden key light from the upper left, a secondary cool blue rim light outlining his right shoulder and turban as if from starlight. The figure, desk and laptop are fully visible with no cropping except the desk legs at the bottom edge. **Isolated on a perfectly flat, uniform pure green (#00FF00) background with no shadows and no room behind him.** No text, no logos.

### P2: Astrolabe rings (spinning ornament, like Shopify's armillary sphere)
**File:** `assets/figures/astrolabe.png` → cut into `ring-1.png` … `ring-4.png` · 16:9 · 3840×2160

> [STYLE BLOCK] A technical prop sheet showing four separate, perfectly circular **brass rings from an Islamic armillary sphere / astrolabe**, laid out flat facing the viewer in a row with generous space between them, each a slightly different size (from large to small). Each ring is burnished antique brass with engraved Arabic-style decorative bands of tiny geometric dots and degree tick marks (decorative only, no readable letters), warm golden highlights on the upper left edges and darker bronze tones on the lower right. One ring has small star-shaped pointers, another a delicate pierced filigree pattern. Painted in rich oil technique with metallic sheen. **Flat uniform pure green (#00FF00) background, no shadows, rings not overlapping.** No text.

---

## 6. Storytelling (Ibn Sina)

What happens: the scene starts **zoomed into the window in the centre**, then pulls back to reveal the room (just like Shopify's "Agentic" window painting). Ibn Sina stands in front. Script/research cards float past.

### ST1: Library background plate
**File:** `assets/story/bg.jpg` · 16:9 · 3840×2160 · **no people**

> [STYLE BLOCK] The interior of a grand 11th-century Persian scholar's library at late afternoon, painted with no people in it. A deep, symmetrical one-point-perspective composition. In the **exact centre** is a tall pointed horseshoe-arch window with carved stucco muqarnas above it, opening onto a beautifully detailed miniature view of a sunlit Persian garden with a long reflecting pool, cypress trees and a distant turquoise dome; this window view must be finely detailed because the camera starts zoomed into it. Around the window, the walls are lined floor to ceiling with wooden shelves of leather-bound manuscripts, rolled scrolls, brass astronomical instruments, glass alembics and ceramic jars. Patterned Persian carpets on the floor, a low wooden lectern on the right, hanging pierced-brass lanterns. Golden light streams in through the window and from the upper left, with dust motes in the air, cool blue shadows deep in the corners. Leave the lower-left foreground relatively calm and dark, because a figure will stand there. No text, no readable writing.

### ST2: Ibn Sina cut-out
**File:** `assets/story/figure.png` · portrait 2:3 · 2400×3600 · transparent PNG

> [STYLE BLOCK] Full-length painted figure of IBN SINA [paste character anchor], standing in a thoughtful contrapposto pose, turned three-quarters to the right. In his left hand he holds a large open leather-bound manuscript resting against his forearm; in his raised right hand he holds a **modern tablet with a stylus**, painted in the same oil technique, as though annotating a script. He gazes slightly upward with an inspired expression, as if an idea just arrived. His lapis-blue and cream robes fall in heavy sculptural folds with a fine gold border. Strong warm light from the upper left, cool blue shadows on his right. Entire figure visible from turban to feet, nothing cropped, generous empty space around him. **Isolated on a perfectly flat, uniform pure green (#00FF00) background, no shadows, no floor.** No text.

### ST3: Storytelling props sheet
**File:** `assets/story/props.png` → `prop-1.png` … `prop-3.png` · 16:9 · 3840×2160

> [STYLE BLOCK] A prop sheet of three separate objects painted in classical still-life oil technique, evenly spaced in a row with lots of empty space between them. Left: an **open illuminated manuscript book** with gilded margins and lapis-blue geometric border decoration, pages slightly fanned as if mid-turn (the text areas are abstract painterly marks, nothing readable). Centre: a **reed pen (qalam) and a small brass inkwell** with an engraved lid. Right: a **stack of three loose cream index cards** tied with a thin red silk thread, tilted, edges slightly curled (no writing). Warm golden light from the upper left, soft cool shadows, as if floating. **Flat uniform pure green (#00FF00) background, no shadows, objects not touching.** No text, no letters.

---

## 7. Process (Al-Jazari)

What happens: zooms out from a detail in the workshop. Al-Jazari works on a modern cinema camera. Storyboard/render cards and gears float past. Your 3 reels sit in the cream section below.

### PR1: Workshop background plate
**File:** `assets/process/bg.jpg` · 16:9 · 3840×2160 · **no people**

> [STYLE BLOCK] The interior of a 12th-century engineer's workshop in the Artuqid palace at Diyarbakır, painted with no people in it. Symmetrical composition with a tall pointed arch at the **exact centre**, framing a magnificent **elephant water clock**: a life-size painted elephant carrying an ornate tower with a domed pavilion, mechanical figures, a phoenix on top, brass bowls and falcons. The clock is the finely detailed focal point because the camera starts zoomed into it. Around the arch: heavy wooden workbenches covered in brass gears, cogwheels, water-raising devices, pulleys, rolled technical drawings and tools; a wall of hanging instruments; warm copper and brass everywhere reflecting golden light from high windows on the upper left. Sawdust and dust motes in the light beams, deep cool blue-brown shadows in the corners. Leave the lower-left foreground calm and slightly darker for a figure. No text, no readable writing.

### PR2: Al-Jazari cut-out
**File:** `assets/process/figure.png` · portrait 2:3 · 2400×3600 · transparent PNG

> [STYLE BLOCK] Full-length painted figure of AL-JAZARI [paste character anchor], standing beside a **modern professional cinema camera on a wooden tripod**, painted in the same oil technique, with a matte black body, a large lens, a small monitor and a top handle. He bends slightly forward, one eye close to the camera's monitor, adjusting the lens focus ring with his right hand, while his left hand holds a small brass gear he has clearly just used to modify the tripod. His leather apron and rolled sleeves show he is mid-work. His expression is delighted, absorbed curiosity. Warm golden light from the upper left, cool shadows on the right, polished brass highlights. Entire figure and the full camera-and-tripod visible, nothing cropped, generous space around. **Isolated on a perfectly flat, uniform pure green (#00FF00) background, no shadows, no floor.** No text, no logos.

### PR3: Process props sheet
**File:** `assets/process/props.png` → `prop-1.png` … `prop-3.png` · 16:9 · 3840×2160

> [STYLE BLOCK] A prop sheet of three separate objects painted in rich oil still-life technique with metallic sheen, evenly spaced in a row with lots of empty space between them. Left: **two interlocking brass cogwheels** with pierced arabesque spokes, viewed face-on (these will spin). Centre: an **old film reel** of dark metal with a loose curl of 35mm film unspooling in an elegant S-curve, the frames showing tiny abstract warm-toned images. Right: a **brass-and-wood film clapperboard** with geometric inlay, half open. Warm golden light from the upper left, glossy highlights, cool shadows. **Flat uniform pure green (#00FF00) background, no shadows, objects not touching.** No text, no letters.

---

## 8. Growth (Ibn Battuta)

What happens: zooms out from a distant harbour seen through an arch. Ibn Battuta "vlogs" his journey. Posting/report cards float past.

### G1: Journey background plate
**File:** `assets/growth/bg.jpg` · 16:9 · 3840×2160 · **no people**

> [STYLE BLOCK] A vast travel panorama at golden sunset, painted with no people in it, seen from the shaded terrace of a caravanserai. Foreground: the edges of a carved sandstone terrace with a pointed arch framing the centre of the image, potted palms and a woven rug. Through the arch, in the **exact centre**, is a finely detailed busy medieval harbour: wooden dhows with triangular lateen sails, a lighthouse tower, warehouses and a distant domed city on the coast. The centre must be detailed because the camera starts zoomed into it. Beyond: a long caravan route winding over golden desert dunes toward far blue mountains, with a line of tiny camels silhouetted on a ridge. Sky glowing apricot, rose and gold, with long purple clouds. Warm golden light from the upper left, cool lilac shadows. Leave the lower-left foreground calm for a figure. No text.

### G2: Ibn Battuta cut-out
**File:** `assets/growth/figure.png` · portrait 2:3 · 2400×3600 · transparent PNG

> [STYLE BLOCK] Full-length painted figure of IBN BATTUTA [paste character anchor], striding forward mid-step toward the right with energy and joy. His left hand grips his wooden walking staff. His right arm is raised high, holding a **modern smartphone on a short selfie stick**, painted in the same oil technique, angled toward himself as though recording a travel vlog; the phone's light softly illuminates his smiling face. The hood of his off-white burnous is pushed back, the wool blowing in the desert wind, his satchel bouncing at his hip, a rolled map tucked under it. Expression: delighted, adventurous grin. Warm golden sunset light from the upper left, cool lilac shadows on the right. Entire figure visible from head to sandals, nothing cropped, generous empty space around him. **Isolated on a perfectly flat, uniform pure green (#00FF00) background, no shadows, no ground.** No text, no logos.

### G3: Growth props sheet
**File:** `assets/growth/props.png` → `prop-1.png` … `prop-3.png` · 16:9 · 3840×2160

> [STYLE BLOCK] A prop sheet of three separate objects painted in classical oil still-life technique, evenly spaced in a row with plenty of empty space between them. Left: a **partially unrolled antique parchment map** with painted coastlines, tiny ships, a compass rose and decorative borders (no readable place names). Centre: an **antique brass magnetic compass** in an open hinged case, the needle glinting. Right: a **paper airplane folded from a page of an illuminated manuscript**, gliding at an upward angle with gold-edged geometric decoration on its wings (abstract marks only, nothing readable). Warm golden light from the upper left, soft cool shadows, as if floating. **Flat uniform pure green (#00FF00) background, no shadows, objects not touching.** No text.

---

## 9. Contact (the finale hero)

What happens: zooms out over a grand courtyard while gold geometry draws itself, then "Let's make your history." rises. Salahuddin extends his hand to the viewer, inviting them in.

### C1: Courtyard background plate
**File:** `assets/contact/bg.jpg` · 16:9 · 3840×2160 · **no people**

> [STYLE BLOCK] A breathtaking grand courtyard of a medieval Islamic palace at blue hour, painted with no people in it. Perfectly symmetrical composition: a long rectangular reflecting pool runs from the foreground to the **exact centre**, where a monumental iwan (a towering pointed-arch gateway) with intricate muqarnas and turquoise-and-gold tilework glows warmly from within; the centre must be finely detailed because the camera starts zoomed into it. Arcades of slender columns and pointed arches line both sides, each arch holding a glowing pierced-brass lantern. Orange trees in planters, the first stars appearing in a deep indigo-to-teal sky, a slim crescent moon above the iwan. The warm lantern light reflects in the still water, contrasting with the cool blue dusk. The bottom third should be slightly darker and calmer, because large white text will sit over it. No text.

### C2: Salahuddin invitation cut-out
**File:** `assets/contact/figure.png` · portrait 2:3 · 2400×3600 · transparent PNG

> [STYLE BLOCK] Three-quarter-length painted portrait of SALAHUDDIN AYYUBI [paste character anchor], standing and facing the viewer almost frontally, turned just slightly to the left. He extends his right hand forward toward the viewer, palm up, in a warm and gracious gesture of invitation, as if saying "after you." His left hand rests on the hilt of his sheathed sword. Tucked into his sash is a **modern smartphone**, painted in the same oil technique, its screen lit with a soft warm glow. His expression is welcoming, with a gentle, confident smile and kind eyes. Lighting: warm lantern-gold key light from the lower left and upper left, with a cool blue-hour rim light on his right shoulder and turban. Figure visible from turban to mid-thigh, cleanly cut at the bottom edge, nothing else cropped, generous space around. **Isolated on a perfectly flat, uniform pure green (#00FF00) background, no shadows.** No text, no logos.

### C3: Contact props sheet
**File:** `assets/contact/props.png` → `prop-1.png` … `prop-2.png` · 16:9 · 3840×2160

> [STYLE BLOCK] A prop sheet of two separate objects painted in rich oil still-life technique with metallic sheen, spaced far apart with lots of empty space. Left: an **ornate pierced-brass Ottoman lantern** with a domed top, a hanging chain and coloured glass panels of ruby, emerald and amber, glowing warmly from a flame inside and casting tiny star-shaped light patterns. Right: a **folded cream parchment letter sealed with a deep red wax seal** pressed with an eight-pointed star pattern, tied with a thin gold cord, tilted as if floating. Warm golden light, glossy highlights, cool shadows. **Flat uniform pure green (#00FF00) background, no shadows, objects not touching.** No text.

---

## 10. Checklist

| # | File | Type | Priority |
|---|---|---|---|
| H1 | `assets/hero/scene.jpg` | Plate | ★★★ |
| H2 | `assets/hero/left.png` | Figure | ★★★ |
| H3 | `assets/hero/right.png` | Figure | ★★★ |
| H4 | `assets/hero/prop-1..3.png` | Props | ★★ |
| S2 | `assets/hero/cosmos.jpg` | Plate | ★★ |
| P1 | `assets/figures/salahuddin.png` | Figure | ★★★ |
| P2 | `assets/figures/ring-1..4.png` | Spinning rings | ★ |
| ST1 | `assets/story/bg.jpg` | Plate | ★★★ |
| ST2 | `assets/story/figure.png` | Figure | ★★★ |
| ST3 | `assets/story/prop-1..3.png` | Props | ★★ |
| PR1 | `assets/process/bg.jpg` | Plate | ★★★ |
| PR2 | `assets/process/figure.png` | Figure | ★★★ |
| PR3 | `assets/process/prop-1..3.png` | Props | ★★ |
| G1 | `assets/growth/bg.jpg` | Plate | ★★★ |
| G2 | `assets/growth/figure.png` | Figure | ★★★ |
| G3 | `assets/growth/prop-1..3.png` | Props | ★★ |
| C1 | `assets/contact/bg.jpg` | Plate | ★★★ |
| C2 | `assets/contact/figure.png` | Figure | ★★ |
| C3 | `assets/contact/prop-1..2.png` | Props | ★ |
| S1 | `assets/textures/paper.jpg` | Texture | ★ |

★★★ = needed for the effect · ★★ = adds a lot · ★ = nice extra

**Tips for consistency**
- Generate each character's figure first, then pass it back to the model as a **reference image** ("same man, same face, same clothes") for any later image of him (Salahuddin appears 3 times).
- If a cut-out has a green fringe after background removal, ask the model to "add a 2px soft edge" or use a "defringe" option in your background remover.
- Plates and figures must share the same light direction (warm from upper left). If something looks pasted on, that's usually the cause.
