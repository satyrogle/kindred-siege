# Production routes for a 74 px spearman attack animation (one developer, AI tools)

Researched 20 Nov 2026. Sources are dated where known. "PixelLab MCP reference" means the tool's own reference text returned by `search_help` inside the PixelLab MCP server on 20 Nov 2026 (it has no public page URL, so it is linked to the docs root). Search results on Reddit and Discord were thin: no thread about PixelLab weapon attacks was found, so community evidence comes from two 2026 reviews that summarise Reddit threads.

## 1. What do PixelLab's docs and community say about attack animations, skeleton animation, pinned frames and failure modes? Which tool and settings work best for weapon attacks?

### Takeaway
PixelLab's own reference calls pinned first and last frames "interpolation" and says the end frame is only a target, so morphing in-betweens are the expected result of the route used on 20 Nov, not bad luck. The route its docs describe for exact poses with held identity is the skeleton route (skeleton v3 with a written motion such as the built in `stab` move, every frame drawn from the one reference image), with the weapon handled separately because PixelLab has no weapon field and warns that weapons melt or vanish.

### Cited Findings
- `animate_image` with a last frame is described as "interpolation instead of open-ended animation". Frame count must be even, 4 to 16. It returns the input frame unchanged as index 0, then generated frames. — [PixelLab MCP reference, animate_image](https://www.pixellab.ai/docs)
- In `animate_character` v3 and pixminimax modes, the end frame is "a TARGET, not a frame": it is never pasted in, the last stored frame is "generated toward that pose rather than being a copy of it". So a pinned strike pose is not guaranteed to appear exactly. — [PixelLab MCP reference, animate_character](https://www.pixellab.ai/docs)
- v3 mode stores frames on a grown canvas, not the sprite size: "a 96px character commonly animates at ~132px", 64 px animates at about 84 px, and "there is no keep-native-size option". A 76 px pawn would come back on a bigger canvas and need re-anchoring. — [PixelLab MCP reference, animate_character](https://www.pixellab.ai/docs)
- `animate_with_skeleton_v3` (beta): "Every frame is drawn from the one reference image, so the character keeps its identity while the pose is exactly what you send." 3 to 15 frames, sprite up to 256 x 256, cost 2 to 4 generations, 3 to 6 minutes. Skeleton joints come from `estimate_skeleton` (0.1 generations). — [PixelLab MCP reference, animate_with_skeleton_v3](https://www.pixellab.ai/docs)
- The same reference gives posing advice: "sprites are small, so pose bigger than life". — [PixelLab MCP reference, animate_with_skeleton_v3](https://www.pixellab.ai/docs)
- Custom rigs are supported: `estimate_custom_skeleton` builds a rig for "wings, tails, props" and the `rig` parameter lists "weapons" as a use. So a spear can in principle get its own joints (butt and tip). — [PixelLab MCP reference, animate_with_skeleton_v3](https://www.pixellab.ai/docs)
- `animate_character(mode="skeleton-v3")` without a template takes a written motion. It has a library of 71 humanoid moves including `stab`, `slash`, `chop`, `raise_weapon`, `guard`, `hop_back`, `hit`, with `energy` 0.6 to 1.4 and a `frames` range so moves can be chained (their example: slash on frames 1 to 5, hop_back on 6 to 8). The first call is free and returns the pose format with the character's own numbers. — [PixelLab MCP reference, animate_character](https://www.pixellab.ai/docs)
- Limit of that mode: "there is no weapon field, and nothing is drawn for you"; you only place the hand that holds the weapon. And "Every frame is still redrawn, so small details can shift, but colours hold closer to the character than in template mode." — [PixelLab MCP reference, animate_character](https://www.pixellab.ai/docs)
- PixelLab's help agent, asked about a spear thrust on 20 Nov 2026, said: documentation warns that weapons and shields "may disappear or melt during movement"; pinned endpoints "do not guarantee identical character details between frames"; it recommended keeping the spear on a separate layer and compositing it; it found no documented guidance on baked effects or doubled weapons. — [PixelLab MCP help agent, search_help answer](https://www.pixellab.ai/docs)
- No spear or weapon template exists. The full humanoid template list is unarmed: punches (`cross-punch`, `lead-jab`, `surprise-uppercut`), kicks, `fireball`, `throw-object`, walks, runs, `taking-punch`, `falling-back-death`. Website "template_action" strikes are punch, left punch, high kick, swoop kick, two punch combo, uppercut. — [PixelLab MCP reference, animate_character](https://www.pixellab.ai/docs)
- PixelLab's stated quality ladder for a poor result is: template, then v3, then pixminimax ("delete it, retry, or try the next mode"). It does not rank skeleton v3 in that ladder. — [PixelLab MCP reference, animate_character](https://www.pixellab.ai/docs)
- The Aseprite/website "Animate with skeleton" tool page recommends an iterative loop: generate, make rough manual fixes, regenerate using the fixed frames as init images with inpainting, "gradually increasing init image strength". Modes: "Freeze 1, generate 2 frames" for first passes, and custom freezing so one bad frame (their example, an arm on frame 2) is inpainted while frames 1, 3, 4 stay frozen. — [PixelLab docs, Animate with skeleton](https://www.pixellab.ai/docs/tools/animate-with-skeleton)
- Same page: for consistent faces set "fixed head" to "always" in advanced options; it copies the reference head onto every frame and "works best when the head doesn't need to move much". Canvas sizes are fixed at 16, 32, 64, 128, 256. The page does not mention weapons or attacks. — [PixelLab docs, Animate with skeleton](https://www.pixellab.ai/docs/tools/animate-with-skeleton)
- Independent test (published 1 Jun 2026, updated 21 Oct 2026): in a 6 frame knight walk, "a weapon changes thickness between frames", the sword tip thinned across frames 3 to 5, and frame 4 lost the pauldron silhouette. Verdict: "80% there instantly, 20% manual"; walk touch up took "maybe 10 minutes". — [techsy.io](https://techsy.io/en/blog/meshy-vs-higgsfield-vs-pixellab)
- Independent free tier test (22 Oct 2026): rotations were the strong part; the walk was stiff ("Fine as a placeholder. Not something we'd ship without hand work"). It summarises Reddit threads from Feb, May and Aug 2026: details change between directions ("a cape that disappears facing north-east"), "every sprite needs manual work", "not production quality". "Even happy users describe cleanup in Aseprite as part of the job." The author did not verify the Reddit claims. — [respawnstack.com](https://respawnstack.com/tools/pixellab)

### Inferences
- The 20 Nov failures map onto documented behaviour: morphing = interpolation between two pinned stills (the tool has no model of which pixels are the same body part); changed head = `edit_image_pro_flash` is a free image edit with no identity lock; even timing = these tools return evenly spaced frames and timing is always a hand job afterwards.
- The untested PixelLab route most likely to fix identity is skeleton v3: one reference image (the approved pawn), exact poses, optionally the `stab` library move, then on the website the "fixed head: always" option. A spear thrust barely moves the head, which is the case the docs say fixed head suits.
- The spear should not be left to the model. Either add it as rig joints, or generate the body without the spear and composite a hand drawn or cut out spear per frame (a straight line at a few angles is cheap to place by hand).
- Skeleton frames are still evenly spaced. Generate only the 3 to 5 poses needed (3 frames is the cheapest tier, 2 generations) and set durations by hand.

### Gaps
- No PixelLab changelog, Discord announcement or YouTube video about weapon attacks was retrieved; Discord is not searchable from the web. No user report was found that compares skeleton v3 against pinned frame interpolation for weapon attacks.
- No source on "baked effects" (slash trails drawn into frames) in PixelLab. Likely prompt driven (words like "attack" or "thrust" invite a trail), but that is unsourced.
- The website's "Pro animation" is not offered through the MCP ("v3 or pixminimax replace it"), so its attack quality was not assessed.

## 2. What do other AI sprite tools offer for attacks, and what are their known weaknesses?

### Takeaway
Other tools offer an "attack" preset or image to video, but no independent 2026 test of their weapon attacks was found; the general complaints (frame drift, weapons changing shape, cleanup always needed) are the same as PixelLab's. None was found to offer exact pose control, which is the thing this job needs.

### Cited Findings
- Retro Diffusion has "advanced animation" styles that animate an existing sprite, including a dedicated `attack` style and `custom_action`; a third party skill doc advises setting frame duration deliberately, shorter for attacks than walks. Regular RD animation styles are tied to fixed sizes (32 x 32, 48 x 48). — [Scenario help, Retro Diffusion models](https://help.scenario.com/en/articles/retro-diffusion-models-the-essentials/), [skillsmp Retro Diffusion skill](https://skillsmp.com/skills/chongdashu-vibejam-starter-pack-agents-skills-retro-diffusion-skill-md)
- Scenario hosts Retro Diffusion animation as a model and describes it as producing sprite sheets with low frame counts from one optional input sprite. — [Scenario, Retro Diffusion animation](https://www.scenario.com/models/retro-diffusion-animation)
- Video model then pixelate is a documented hobby route: generate an AI video, import the sheet into Aseprite, split frames, remove background, run a pixel stylizer. Users say chroma key cleanup and Aseprite touch ups are still needed. — [Aseprite Pixel Stylizer devlog](https://youhua-uncle.itch.io/aseprite-pixel-stylizer/devlog/1551554/ai-video-aseprite-pixel-stylizer-easily-generate-pixel-art-sprite-sheet-animations), [ChromaSprite Cleanup + Anchor](https://destrem.itch.io/chromasprite-cleanup-anchor)
- A pixel artist's checklist of AI sprite defects: uneven pixel grid, dozens of near identical colours, a 1 pixel anti aliased fringe; fix by locking a shared palette and keeping feet on one pivot with onion skin. — [itch.io thread, 1x check for AI pixel art](https://itch.io/t/7429405/a-simple-1x-check-for-ai-pixel-art-and-a-free-cleanup-of-one-sprite)
- General purpose video tools are not sprite makers: Higgsfield "is not a 3D generator and it is not a sprite maker". — [techsy.io](https://techsy.io/en/blog/meshy-vs-higgsfield-vs-pixellab)
- One 2026 devlog removed all AI visuals and redrew everything by hand in Aseprite. — [OOO SLOP devlog](https://afortes.itch.io/contora/devlog/1783586/full-aseprite-overhaul-goodbye-ai-visuals-100-hand-crafted-art)
- Research note: video in-betweening models are trained on real video, which "follows strict laws of how objects move" and does not account for stylised 2D motion. — [SketchBetween paper, arXiv 2209.00185 (2022, older)](https://arxiv.org/pdf/2209.00185.pdf)

### Inferences
- Any image to video route (Retro Diffusion attack, Pixel Engine, Wan then pixelate) produces evenly spaced, smoothly moving frames by design. A snappy attack needs the opposite (holds and jumps), so these routes need frame picking and retiming at best.
- Project history agrees: Pixel Engine walks were rejected on 30 Sep 2026 as speckle, and local Wan animation was rejected as janky on 20 Oct 2026 (project memory, not a web source).

### Gaps
- No reliable source found on Ludo, Pixel Engine or Scenario attack quality, or on Retro Diffusion's attack style identity drift. Retro Diffusion's `attack` style is available in this workspace and untested on the pawn.
- No measured failure rates for any tool.

## 3. What do experienced pixel animators say about AI in-betweening versus held key poses for combat?

### Takeaway
No animator was found commenting on AI in-betweening for pixel combat directly, but the craft sources are clear that good attacks are a few strong poses with uneven holds, and that the feeling of motion comes from smears and effects, not from in-betweens. That makes in-betweening the wrong thing to automate.

### Cited Findings
- Raymond Schlitter (Slynyrd, Pixelblog 56, 23 May 2025): every weapon attack is 6 frames. Phases: anticipation (1 frame, held), smear (a few brief frames), follow through (1 frame at full extension, held, "one more pixel into the target", no smear), recover (1 fast frame). — [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- His spear timing in ms: 200, 50, 50, 50, 150, 50, total 550. Sword: 100, 50, 50, 50, 100, 50, total 400. Hammer: 250, 50, 50, 50, 300, 100, total 800. Longer anticipation and follow through holds read as heavier but add input delay. — [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- He says not to put smears on anticipation or recover frames even when the jump between poses is large, because it distracts from the strike. — [Slynyrd Pixelblog 56](https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation)
- Thomas Vasseur (Dead Cells, 25 Jan 2018, older): animation is keyframe based like 2D; attack animations are pose to pose and the VFX give the sense of movement, impact and strength. Interpolation is added only after the key poses work. — [Game Developer, Dead Cells deep dive](https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i-)
- Yossi Kreinin's survey of AI in-betweening for hand drawn animation frames the goal as keeping human animators in control of motion. — [yosefk.com](https://www.yosefk.com/blog/the-state-of-ai-for-hand-drawn-animation-inbetweening.html)
- An itch.io developer: pixel art is among the hardest things for AI because it needs more precision than almost any other art form. — [itch.io post](https://itch.io/post/7674682)

### Inferences
- A spear thrust needs about 4 distinct body poses (ready, wind up, full lunge, recover) plus 1 or 2 smear frames that are mostly a streak on the spear, not a new body drawing. At 74 px, model made in-betweens between wind up and lunge add nothing a 50 ms smear frame would not do better.
- "Even timing" is fixed entirely in the frame durations: the Slynyrd spear numbers are a ready made starting point.
- Effects (thrust streak, hit spark) belong on a separate layer, as in Dead Cells, so they never get baked into the body frames.

### Gaps
- No direct quote from a pixel animator about AI in-betweens for combat was found. No Reddit r/PixelArt thread retrieved.

## 4. For a one person team, which route gives the best attack quality per hour? What hybrid workflows are documented?

### Takeaway
The best supported route is the hybrid: get 4 or so identity locked key poses (from a skeleton posed redraw of the approved sprite), then do timing, smear and spear by hand in Aseprite. The only documented one artist pipeline with proven combat quality is Dead Cells style 3D to pixel, which pays off across many characters and retakes but has a setup cost and unsolved pixel flicker.

### Cited Findings
- Dead Cells: Vasseur was the only artist for about a year. Pipeline: 2D model sheet, 3D model and skeleton in 3DS Max, render very small with no anti aliasing (characters about 50 px tall), export PNG plus normal map per frame, toon shader. Timing retakes are done by moving keyframes, "dozens of times in minutes"; animations and old assets are reused across characters, "sparing me hundred of hours of work". — [Game Developer, Dead Cells deep dive (2018)](https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i-)
- Dead Cells trade offs: flickering pixels were never solved (hand cleaning cost too much) and detail is limited; the team chose animation quality over detail. Some simpler animations were still made by hand. — [Game Developer, Dead Cells deep dive (2018)](https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i-), [Steam forum dev reply](https://steamcommunity.com/app/588650/discussions/0/2741975115060630076)
- Blender versions of the route: render at low sample counts for aliased edges and use Scale and Pixelate compositor nodes (BNPR guide); free "Blender to Pixels" by Astropulse (built on the Lospec Blender Toolkit) adds cleanup and outlining; paid add ons (Pixel Kit, True Pixel Art Generator) do colour reduction and sprite sheet export. Vendor pages, so claims are unverified. — [BNPR pixel art basics](https://bnpr.gitbook.io/bnpr/pixel-art/pixel-art-basics), [Blender to Pixels](https://astropulse.itch.io/blender-to-pixels), [True Pixel Art Generator](https://superhivemarket.com/products/true-pixel-art-generator-v2?search_id=50496948)
- AI can produce a rough 3D mesh in about a minute, but one test needed about 25 minutes of Blender cleanup for a simple chest, and it advises a retopo pass before anything that must deform. — [techsy.io](https://techsy.io/en/blog/meshy-vs-higgsfield-vs-pixellab)
- Spine and cutout rigs on pixel art: rotation and scale break the pixel grid ("perfect texel to pixel mapping is lost"); translation is considered safe; advice is stepped keys, integer offsets, smoothing 0, nearest filtering, and hand drawing the parts that rotate most. One shipped game (Dan the Man) used Spine with pixel art by rotating little. — [Spine forum 16842](https://ko.esotericsoftware.com/forum/d/16842-how-to-keep-pixels-straight-when-animating-pixel-art), [Spine forum 7532, Dan the Man](https://ar.esotericsoftware.com/forum/d/7532-using-spine-with-pixelart-in-dan-the-man), [Godot forum](https://forum.godotengine.org/t/2d-skeleton-animation-im-getting-jaggies-artifacts/74834)
- Soulbound's devlog on a skeleton based pixel character system notes that every weapon and gear piece needs hand drawn frames matched to the skeleton. — [Soulbound devlog](https://soulbound.game/news/how-we-built-a-pixel-art-character-and-cosmetic-system/)
- Rotoscoping: Aseprite supports it through a Reference Layer at a different resolution from the art; image sequences load as an animation or via a GIF. Documented practice is to sample the video sparsely and trace only key poses (one write up picked about 9 poses from every tenth frame). — [Aseprite community, image sequence for rotoscoping](https://community.aseprite.org/t/importing-image-sequence-for-rotoscoping/6333), [LLMWiki rotoscoping summary (secondary, unverified)](https://kulisama81.github.io/LLMWiki/source-rotoscoping-pixel-art)
- Documented AI plus hand hybrids: PixelLab's own loop of generate, rough manual fix, regenerate with fixed frames as init images and inpainting; reviewers' "80% there instantly, 20% manual" and "cleanup in Aseprite as part of the job". — [PixelLab docs, Animate with skeleton](https://www.pixellab.ai/docs/tools/animate-with-skeleton), [techsy.io](https://techsy.io/en/blog/meshy-vs-higgsfield-vs-pixellab), [respawnstack.com](https://respawnstack.com/tools/pixellab)

### Inferences
Ranking for this exact job (one 74 px spearman, existing approved sprite, snappy thrust), with my reasoning rather than a sourced benchmark:

| Route | Does well | Does badly | Verdict for this job |
|---|---|---|---|
| AI key poses plus hand timing (skeleton v3 or character state for 3 to 5 poses, then Aseprite durations, smear, spear) | Uses the approved sprite as the one reference; pose is exact; timing fully controlled; cheap (2 to 3 generations a try) | Small details still shift and need a cleanup pass; spear must be handled by hand | Best fit. Matches Slynyrd and Dead Cells craft (few poses, holds, effects on top) |
| Skeleton posed full clip (skeleton v3 `stab` move, 6 to 8 frames) then drop and retime frames | Identity from one reference, exact poses, weapons can be rig joints | Even spacing, redrawn details, weapon may melt | Good second try; treat output as a pose bank, keep 4 frames |
| Pinned first and last frame interpolation (`animate_image`, v3 with end frame) | Easy | Morphing, end pose not exact, canvas grows, even timing | Failed on 20 Nov; docs explain why. Drop it |
| Template clips | Cheap, consistent | No weapon templates at all | Not usable for a spear |
| Image to video then pixelate (Wan, Pixel Engine, RD attack style) | Fluid motion | Fluid is the wrong goal; drift, speckle, cleanup; already rejected twice in this project | Fail for snappy combat |
| 3D to pixel (Blender toon render, no anti aliasing) | Perfect identity and proportions on every frame; retiming is free; reusable across all future units and weapons | Setup (model, rig, shader matched to an existing hand style sprite); flicker; hard to match an existing PixelLab sprite exactly | Best long run if many units need many attacks; overkill for one clip |
| Spine or cutout rig | Identity perfect, timing free | Rotation breaks pixels at 74 px; a lunge is mostly rotation of limbs and torso | Only for the spear itself and small translations |
| Rotoscope a filmed lunge | Real weight and pose reference | Real motion is slow and soft; needs exaggeration; still hand drawing | Use as pose reference for the skeleton, not as traced frames |

- A cutout trick fits this unit well: the spear is a rigid straight object, so it can be one hand drawn sprite at 2 or 3 angles moved by whole pixels per frame, never generated.

### Gaps
- No source gives hours per attack animation for any route; "quality per hour" above is inference. Vasseur gives no per animation times beyond "minutes" for retakes.
- No devlog of a shipped 2026 game documenting AI key poses plus hand timing for attacks was found.
- Whether a Blender render can be made to match the existing PixelLab pawn closely enough to sit beside its idle and walk clips is untested.

## 5. How do you keep a character's identity identical across edited key poses (same helmet, proportions, palette)?

### Takeaway
Do not make key poses with a free image edit. Use tools that redraw from one fixed reference (skeleton v3, character states), lock the palette with the palette parameters, copy the head from the approved sprite, and finish by hand; PixelLab itself says identity is not guaranteed across separately edited poses.

### Cited Findings
- `animate_with_skeleton_v3` draws every frame from the single reference image, "so the character keeps its identity while the pose is exactly what you send". The first frame's skeleton must match the image, or it "quietly costs transparency and colour accuracy". — [PixelLab MCP reference, animate_with_skeleton_v3](https://www.pixellab.ai/docs)
- "Fixed head: always" copies the reference head onto each frame; best when the head moves little. — [PixelLab docs, Animate with skeleton](https://www.pixellab.ai/docs/tools/animate-with-skeleton)
- `create_character_state` makes a variant that "ALWAYS preserves the SAME individual's face and identity", keeps body type and proportions, accepts pose edits such as "fighting pose", and has `use_color_palette_from_reference` to snap to the source palette. Cost 10 generations for art up to 84 px (so 10 for the pawn), and it redraws all rotations. — [PixelLab MCP reference, create_character_state](https://www.pixellab.ai/docs)
- `animate_character` in v3, pixminimax and skeleton v3 modes takes `palette` (2 to 256 hex colours) and `max_colors`: "every frame uses only these". — [PixelLab MCP reference, animate_character](https://www.pixellab.ai/docs)
- PixelLab's help agent: make key poses from copies of the same character image changing only the pose, keep the weapon on a separate layer; "the docs do not guarantee identity preservation across separately edited poses". — [PixelLab MCP help agent, search_help answer](https://www.pixellab.ai/docs)
- Inpainting with frozen frames lets only the changed region (an arm) be redrawn while the rest of the frame is kept. — [PixelLab docs, Animate with skeleton](https://www.pixellab.ai/docs/tools/animate-with-skeleton)
- Hand side checks: lock a shared palette and hold the feet on one pivot using onion skin. — [itch.io thread, 1x check for AI pixel art](https://itch.io/t/7429405/a-simple-1x-check-for-ai-pixel-art-and-a-free-cleanup-of-one-sprite)
- 3D to pixel gives identity for free, since every frame is the same model rendered. — [Game Developer, Dead Cells deep dive (2018)](https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i-)

### Inferences
- A strict recipe from these facts: (1) pass the pawn's exact palette as `palette`; (2) generate poses by skeleton from the approved frame; (3) paste the approved head (helmet) pixels over each frame by hand or with fixed head, shifting by whole pixels only; (4) inpaint only limbs when a pose is wrong; (5) check each frame against the idle frame with onion skin for height and foot pivot.
- In a thrust the head and helmet do not need to change shape at all, so head pixels can be literally copied. That removes the "changing head" failure by construction rather than by luck.
- The existing hit and death clips of the pawn are also a pose bank of the same character; a frame from them may serve as a wind up or recover base.

### Gaps
- No user evidence on how well skeleton v3 or character states hold a helmet at 74 px; both are documented claims by the vendor (skeleton v3 is marked beta).
- Whether `create_character_state` output keeps the spear intact in a lunge pose is untested.
