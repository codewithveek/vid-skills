# Memory: vid-skills × Hidden in Plain Sight

Exported 7 Dec 2026. Paste this file into a new session (or point the agent at it) to pick up where this one left off. Companion docs in this repo: `docs/playbooks/hidden-in-plain-sight.md` (channel data and rules) and `AGENTS.md` (how the codebase works).

---

## 1. Who and what

- **Owner:** Lucky Victory. Runs the channel and posts the videos by hand.
- **Channel:** "Hidden in Plain Sight", YouTube handle **@hiddeninplainsight1_tv** (channel ID `UCZ0iWsZnLnzYIVCqE69mcbg`). Short videos on the surprising origins of everyday things. About 19 subscribers, 14K lifetime views as of early Dec 2026. Audience 72% male, 58% aged 25–44. 96% of views come from the Shorts feed.
- **Tool:** `vid-skills` (github.com/codewithveek/vid-skills), our own pipeline. Work branch `ccr-ff39f18b-puslu8`, draft PR #1. About 106 commits on the branch.
- **Analytics access:** the vidIQ connector (`mcp__vidIQ__*`) can read the channel's YouTube Studio analytics (`vidiq_channel_analytics` with `dimensions:["video"]`, `filters:"creatorContentType==shorts"`) and video metadata (`vidiq_get_videos_by_ids`).

## 2. Standing preferences (always follow)

1. **Deliver with every video:** title, description, 2–3 hashtags, credits and pinned comment. Since the last batch this comes as one copy sheet (`.md`) per batch, plus the `.mp4` and `.srt`.
2. **Fact-check every claim** against sources (Wikipedia and better). Drop or hedge anything weakly sourced, and present legends as legends. The description carries the source URLs.
3. **Hook:** the claim in the first 2 seconds, first line ≤ 12 words, curiosity-driven. No intro, no "did you know".
4. **Poster cut only.** `posterMode` defaults to `"on"`, so only one render is made. The red title has no grey shadow.
5. **Comments come from honest debates,** never deceptive rage bait.
6. **Leave old videos alone** (don't re-edit published ones).
7. **End card and watermark show `@hiddeninplainsight1_tv`.** The old `.tv` handle was wrong.
8. **Commits:** commit and push every change, ending each commit message with the two attribution lines the session supplies. Never put a model name in commits or PRs.

## 3. Current format rules (from the channel's own data)

- **Length:** 35–45 s. The 60–90 s "science of you" editorial videos underperformed, so that format is parked.
- **Angle,** best first:
  1. Invented for something else / by accident.
  2. Settle the debate with a real ruling or document.
  3. Word origins of everyday things.
  4. Myth-busts.
- **Show the object** on screen within 3 s.
- **Close:** a spoken pick-a-side question over a two-sided card, then the handle end card. No spoken "follow for more". Built with the `ASK()` helper in `examples/replay/tools/mk.py`.
- **Title:** the plain claim, ≤ 60 characters, no hashtags in the title, no "..." teasers.
- **Hashtags:** 2–3, all about the subject, in the description. Never add unrelated trending tags.
- **Posting:** at most 2 a day, at least 6 hours apart, and never re-upload a Short. Three Shorts got 2–5 views when four went up in one burst; a repost got 2 views.
- **Pinned comment:** the owner answers their own question first, to start the thread. Comments are still near zero.

## 4. Performance so far (YouTube Shorts)

- **Before the new format** (1 Oct – 29 Nov):

  | Short | Views | % viewed |
  | --- | --- | --- |
  | Turkey named after Turkey | 1,269 | 76% |
  | Pencils | 1,168 | 38% |
  | Halloween | 1,136 | 30% |
  | Lightning | 1,114 | 32% |
  | Hot dog | 1,099 | 38% |
  | Traffic lights | 738 | |
  | Hawaiian pizza | 734 | |
  | GIF | 557 | |

  - "Two sleeps" was watched 210% of its length (people rewatched it).
  - The Christmas batch and the editorial batch got 18–138 views each.
- **New format** (27 Nov – 6 Dec):

  | Short | Views | % viewed |
  | --- | --- | --- |
  | Ketchup | 1,223 | 37% |
  | Eraser | 1,222 | 58% (best) |
  | Super Glue | 1,199 | 38% |
  | Kleenex | 1,127 | 31% |
  | Pringles | 1,016 | 49% |
  | Hello/ahoy | 873 | 45% |
  | Treadmill | 463 | |
  | Bubble wrap | 158 | |
  | Coca-Cola | 154 | |

  - Slinky and Listerine had 27–39 views at 2 days old.
  - Chainsaw (3), tomato court (5) and Mayday (2) were all burst uploads.
- **Subscribers:** about 1 per 1,000 views. **Monetisation** is far off (1K subscribers + 10M Shorts views in 90 days).
- **Open idea, not yet answered by the owner:** add a corner series label ("Invented for something else #14") and a silent 1-second follow nudge, to turn viewers into subscribers.

## 5. Production status (as of 7 Dec)

- **Built and delivered, waiting to be posted** (the owner decides the schedule): Jaffa Cakes, microwave, Play-Doh, burrito; potato chip myth and popsicle (delivered 7 Dec, with `copy-sheet-chips-popsicle.md`). Check vidIQ for which have gone live.
- **Scripted, fact-checked and committed, but NOT voiced:** Post-it, Velcro, fortune cookies, tea bag, chewing gum, ice cream cone, Dom Pérignon/champagne, Pez. Replays are in `examples/replay/<name>.json`, generated by `topics-batch-10a.py` and `topics-batch-10b.py`.
- **Blocker:** the ElevenLabs account is out of credits (70 of 40,000 left; the next video needs about 73+ per request and about 1,500–2,000 per Short). Options put to the owner, no answer yet:
  1. Top up or wait for the reset (recommended, keeps the Brian voice).
  2. Free local Kokoro voice (sounds different).
  3. Another paid TTS such as OpenAI or Cartesia (needs a key).
- **Ideas not yet made:**
  - Kids' "debate" angle repeats are fine.
  - From the owner's audit list, all done except corn flakes and toilet paper, which were made earlier.
  - Possible next: sandwich/Earl of Sandwich (hedge), sunglasses and Chinese judges (hedge), graham crackers (sensitive, skipped).

## 6. Every replay made (all in `examples/replay/`)

- **Framed explainers (older):** yellow-stop-signs, ampersand, bulls-red, ok-word, qr-codes, jack-o-lantern, lightning-twice, robot-word, halloween-history, dia-de-muertos, guy-word, remembrance-poppy, turkey-sleepy, turkey-word, black-friday, xmas-word, mistletoe, santa-red, save-icon, qwerty, times-square-ball, rudolph, gift-wrap, christmas-lights, boxing-day, bacon-eggs, corn-flakes, two-sleeps, sleep-tight, at-sign, traffic-lights, jeans-rivets, power-button, first-bug, history-of-ai.
- **Debates:** toilet-paper, hawaiian-pizza, milk-first, gif-jif, oxford-comma, hot-dog-sandwich.
- **Editorial "science of you"** (parked): yawn-love, tickle-yourself, recorded-voice.
- **December:** cyber-monday, advent-calendar, candy-cane, jingle-bells, christmas-tree-picture, christmas-crackers, reindeer-names.
- **Evergreen:**
  - new-year-resolutions, xoxo-kiss, ring-finger-vein, bless-you-sneeze
  - hello-ahoy, yellow-pencils, bubble-wrap-wallpaper, barcode-sand, mayday-french, jeans-watch-pocket, ketchup-no-tomatoes, eraser-accident
- **New format:**
  - chainsaw-childbirth, superglue-too-sticky
  - kleenex-makeup, tomato-vegetable-court, jaffa-cakes-court, pringles-not-crisps, coca-cola-medicine, microwave-candy-bar, playdoh-wallpaper, treadmill-prison, listerine-floor-cleaner, slinky-shelf, burrito-not-sandwich
  - potato-chip-myth, popsicle-accident
  - unvoiced: post-it-failed-glue, velcro-burrs, fortune-cookie-japanese, tea-bag-myth, chewing-gum-tires, ice-cream-cone-myth, champagne-dom-perignon, pez-for-smokers

## 7. How to build a video (runbook)

1. **Probe images.** Pexels plus Wikimedia contact sheet:
   `python3 -I examples/replay/tools/probe.py OUT.jpg "photo:<query>" "video:<query>" "wm:<commons search>"`
   - Needs `PEXELS_API_KEY`, which is set in the environment.
   - Keep Wikimedia probes small and never run them during a build: Wikimedia rate-limits this container with HTTP 429, sometimes with retry-after 600 s.
2. **Write the topic script.** Use the helpers in `examples/replay/tools/mk.py`:
   - `L`, `B`, `C`, `S`: lines, beats, claims, sources.
   - `pxb(pexelsId, prompt, label)`, `broll(commonsTitle, prompt, label)`: image shots.
   - `icon`, `tw`, `stat`, `versus`, `sh`: motion cards and shots.
   - `ASK`, `copy`, `out`: question close, copy, file output.

   `batchlib.py` adds a `video(...)` one-call wrapper; see `topics-batch-11.py` for the pattern. Name the output `<slug>.json`.
3. **Validate:** `npx tsx examples/replay/tools/validate.mts <slug> ...` checks the schemas and prints the narration exactly as it will be spoken. Check numbers and names there.
4. **Build** (Brian voice, Wikimedia+Pexels stock, poster cut, handle):
   - New video: `bash examples/replay/tools/build.sh <outDir> make <slug>:<dir>:<job>:<name> ...`
   - Re-run stages: `bash examples/replay/tools/build.sh <outDir> resume <slug>:<dir>:<job>:<name>:storyboard,assets,timeline,sound,compose,render,qa,copy`
   - It prints the HyperFrames check, the assets, render stats and the QA score, and writes `<name>.mp4/.srt` plus `sheet/sheet.jpg`.
5. **Review the contact sheet** before delivering. Fix flagged issues by splitting shots or moving `anchor` words earlier:
   - `line_unread` (a card on screen too short)
   - `long_hold` (> ~6 s)
   - `slow_pacing`

   The end-card `contrast_aa_failure` is a known false positive.
6. **Commit, push, deliver** the mp4, srt and copy sheet.

**Environment notes**
- **ElevenLabs key** is a network secret injected by the proxy (header `xi-api-key`). Node needs `NODE_USE_ENV_PROXY=1` and `ELEVENLABS_API_KEY=proxy-injected`; build.sh sets both. The key is restricted and can't read subscription info.
- **Voices:**
  - Brian `nPczCjzI2devNBz1zQrb`: the framed style, the channel voice.
  - Sarah `EXAVITQu4vr4xnSDxMaL`: the editorial style. The owner wanted to try a male voice; Eric `cjVigY5qzO86Huf0OWal`, Daniel, Chris and George were sampled, and none has been chosen.
- **ElevenLabs Music works** (`/v1/music`): we made 113 BPM Afro-house drum grooves to match a reference clip. The sound-effects endpoint does not hold tempo.
- **If the container is rebuilt:** run `pnpm install`. The scratchpad is wiped, so the delivered mp4s are lost. The replay JSON in git rebuilds everything, but it costs ElevenLabs credits.

## 8. Code changes made in this session (all on the branch)

- **Motion system** (`core/src/hyperframes/motion.ts`): springs and eases, a text animator, blur crossfades, glow.
- **Editorial style and scenes** (`editorial.ts`, `styles/editorial.ts`, bundled OFL fonts), procedural music pad, `pexels:<id>` pins.
- **Stock picking:**
  - A labelled `intitle:` archive shot only accepts Wikimedia (`titleSearch`). If Wikimedia fails you get a placeholder, never a mislabelled stock photo.
  - Provider pins (`pexels:123`) only query their own provider, so they don't burn Wikimedia's rate limit.
- **Speech normaliser:**
  - Model numbers after an acronym ("IBM 1401" → "fourteen oh one").
  - The day after a capitalised month ("May 8" → "May eighth").
  - Pronunciations: m'aider → Mehday, gif → giff and others.
- **Prompts:** titles are the plain claim with no hashtags, 2–3 relevant hashtags, and a question close by default.
- **Tools:** replay tools now live in the repo (`examples/replay/tools/`). The channel playbook is at `docs/playbooks/hidden-in-plain-sight.md`.
- **Tests:** 80 passing (`pnpm test`); typecheck is clean.

## 9. Lessons learned

- **Wikipedia pages can't be trusted blindly as summaries.** Fact-check agents found several popular claims unsupported:
  - Slinky "made for ship instruments"
  - Pringles "£100 million / potatoness"
  - Kleenex "customers wrote in"
  - ketchup "sold as medicine"
  - chainsaw "1780"
  - Pez candy (not the dispenser) "for smokers"

  Always verify against the verbatim page text.
- **Search results can be misleading:**
  - "Levi Strauss" image searches on Wikimedia return Claude Lévi-Strauss, the anthropologist.
  - Generic stock under a specific label (a "Florida beach", "Thomas Edison" over a light bulb) is a factual claim. Drop the label or pin the exact archive file.
- **Retention is the weak spot (30–50%).** The best holders open on a question or checkable claim: turkey 76%, eraser 58%.
- **Copycats exist:** a 375-subscriber channel posted a Short titled word-for-word like our bubble wrap hook.
- **Owner FAQ, how to get subscribers:** a recurring series label, promising the next one, a silent visual follow nudge, the pinned comment, and keeping the question close. A spoken "subscribe" at the end mostly doesn't work on Shorts.
