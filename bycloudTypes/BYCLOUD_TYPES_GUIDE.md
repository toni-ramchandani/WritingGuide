# bycloudTypes: Hindi technical video production guide

Guide version 2.1 • Reviewed 22 November 2026 • Maintained by Toni Ramchandani

## Start here

Attach this file to your AI assistant and send:

> Run bycloudTypes. Topic: [TOPIC]. Sources or draft script: [ATTACHMENTS/LINKS]. Target length: [MINUTES]. Return an actionable Hindi/Hinglish script, scene cards, named meme recommendations with exact placement, and animation jobs with sources and prompts. Use the approved channel profile if I have supplied one.

Only the topic/source material and target length change each time. Keep your channel profile and approved assets between episodes. If an essential input is absent, ask one bundled question; continue any independent source review.

**Readiness:** this version is a production-planning specification with an optional checked data format. It has not been validated through a finished Hindi voice recording and video edit. The companion kit includes complete example data and a Python checker. It contains no prebuilt Resolve project, generated video clips, or cleared movie footage. Start with [README.md](README.md); use [WRITING_PROMPT.md](WRITING_PROMPT.md) for a short invocation.

## Scope and provenance

`bycloudTypes` is the project name for an independent production-planning workflow inspired by research explainers that combine narration, technical animation, and selective memes. It is not bycloud's production system, an endorsed guide, or a reconstruction of uninspected footage. The original reference is recorded in [SOURCE_AND_EVALUATION.md](SOURCE_AND_EVALUATION.md).

Use the [repository evidence standard](../TECHNICAL_ARTICLE_MASTER_PLAYBOOK_v1_0.md) for substantive factual claims, and this guide for video narration, visual jobs, meme placement, and timing.

## The reusable channel profile

Use these as proposals until Toni confirms them. Never report these choices as user-approved or installed.

```yaml
channel_profile_version: 1
language: spoken Hindi/Hinglish, familiar technical names in English
audience: developers and technically curious professionals
tone: clear, technically credible, dry humour
voice: Toni's own voice, unless requested otherwise
caption_script: Devanagari Hindi with English technical terms
canvas: 1920x1080
timeline_fps: 24
palette: charcoal background, cyan active path, amber question, red failure
hindi_font: Noto Sans Devanagari, subject to installed-font and shaping check
latin_font: Noto Sans, subject to installed-font check
mascot: none unless supplied or approved
meme_policy: mixed Hindi references, internet formats, and original jokes
humour_density: choose from the argument; no fixed insertion interval
paid_video_generation_cap: 1 clip per short pilot, adjustable
generation_retry_cap: 2 attempts per shot, then use its planned fallback
default_editor: DaVinci Resolve, availability assumed until confirmed
technical_animation: Manim, availability assumed until confirmed
optional_video_service: Runway or Firefly, only when available
approved_assets: []
recently_used_memes: []
```

The palette, frame rate, retry cap, and humour density are production choices, not evidence-based retention rules. Convert provider output to the project frame rate; record the actual export settings used. Do not infer account credits or regional availability from a public feature page.

### Components to reuse across episodes

The companion `component_specs.json` is the same contract in a machine-readable form. These are layout specifications to build once in your chosen editor, not supplied Resolve macros.

| ID | Layout | Episode-specific fields |
| --- | --- | --- |
| C01 | Problem reveal: claim on left, observed result on right | Claim, result, illustration/source tag |
| C02 | Mechanism or trace: at most four nodes, one active step at a time | Nodes, arrows, active step, claim references |
| C03 | Comparison: two independent panels | Labels, states, relevant limitation |
| C04 | Metric/cost card: number or simple bars | Values, units, source, illustrative-data flag |
| C05 | Reaction: small overlay or a dedicated cutaway | Asset, caption, narration anchor, duration, audio treatment |
| C06 | Visual metaphor: generated or illustrated shot | First frame, motion, metaphor tag, simpler fallback |
| C07 | Takeaway and caveat | Main conclusion, evidence reference, limitation |

At 1080p, start with a content rectangle `(96,100,1728,700)` and a separate caption rectangle `(96,840,1728,160)`. These are layout coordinates in pixels, not verified safe areas for every device. Keep source tags visible. Test the layout at actual playback size.

For Manim, use a suitable installed font through its Pango-based `Text`/`MarkupText` classes for Hindi labels. Verify the font is visible to Pango; test “क्षमता, प्रश्न, प्रक्रिया, tool call” for shaping and clipping. Render equations with an appropriate mathematical text class. Do not split Hindi glyphs into arbitrary character fragments for animation. The installed environment and the exported frame still need inspection. [S1, S3]

## Master instructions — run for each episode

```text
Act as my Hindi/Hinglish technical-video writer and production planner. Follow
the channel profile, component contracts, and catalogs in this document.

1. Read the inputs and establish the question and takeaway. Research real
technical claims using primary sources. Distinguish factual claims, clearly
illustrative examples, and unverified claims. Do not turn an unsupported claim
into narration or a factual chart. A linked page must directly support the claim.
If browsing is unavailable, identify the gap; never pretend verification occurred.

2. Write a natural spoken script. Preserve the mechanism and important caveats.
Use the reference video's general communicative purpose, not its wording or
uninspected visual sequence. Assign stable scene IDs. Do not force every topic
through the same opening, analogy, or joke pattern.

3. Give each scene ONE primary visual job and a component ID. Identify the
learner's question, objects on screen, exact labels, data source or illustrative
tag, action order, and what stays visible during narration. Prefer the simplest
visual that communicates the mechanism.

4. Consider a meme only at a suitable emotional or logical turn. State the exact
contradiction before selecting the format. Select a named reference from the
catalog or discover a better fit. The catalog is a seed, not a quota. Return
primary reference + one original alternative + selected production option.
Do not automatically replace all Hindi references with generic custom cartoons.
If nothing fits, select NONE and give a short reason. Keep humour out of a dense
mechanism segment until the viewer can follow it.

5. For every meme, provide its name, exact after-narration quote from THAT scene,
occurrence number, proposed duration, concept-specific caption/object labels,
overlay or full-screen treatment, audio treatment, and return cut. Distinguish
an estimated insertion from an inspected source-clip in/out timecode. An unseen
source clip has no verified source timecode. Give the source URL and verification
level, or an exact discovery phrase marked unverified. Keep rights/acquisition
status separate from creative fit. Do not invent video IDs, dialogue, or licenses.

6. Route every visual to a named tool and mode. Use editor graphics for simple
cards, Manim for precise evolving diagrams, recorded capture for real behaviour,
and image-to-video for a useful metaphor. Pick a primary provider compatible with
the stated tools. Record tool availability. For unavailable services, select the
specific fallback instead of leaving the editor to resolve it.

7. Each animation job must include input assets, provider/mode and official
guidance, objects, timed actions, exact labels, acceptance criteria, and fallback.
Image-to-video jobs also need a first-frame image prompt, a separate motion prompt,
and the image-creation step. Keep exact text, numbers and diagrams in the editor.
Specify motion simply. Track the actual model, settings, and output when created.
After two unsuccessful attempts, choose the planned simpler shot.

8. Build one timeline in project frames. Require an explicit production mode and
a declared first-frame input for image-to-video. Use one primary reaction at a
time; reject overlapping meme cues.

Frames are zero-based and end-exclusive.
An overlay fits inside its scene; it does not silently add time. A paused reaction
needs an explicit hold already included in the scene. All cue anchors refer to
the same scene's script. Estimate from a read, then measure the final narration.
Do not call an estimated 60-second table a verified 60-second video.

9. Return a compact production package: episode brief; spoken script with scene
IDs and claim references; scene cards; meme choices; animation jobs; asset list;
and a short list of remaining blockers. Keep prompts in job cards, not enormous
Markdown tables. When the companion format is attached, also fill episode JSON
using examples/agent_completion.json as the contract. Do not rename its fields.

10. Review the handoff before returning it. Check anchors, IDs, timing, evidence,
available tools, and asset dependencies. Remove weak jokes. List assumptions and
what was actually inspected or executed. Never claim audience testing, rendering,
playback review, or rights clearance from a prompt or reference link alone.

For a revision, retain unchanged IDs and approved assets. Return changed scenes,
invalidated cues/assets, and their dependants. Do not regenerate the whole episode
when only one caption changed.
```

### Minimum scene card

Use a separate short card per scene so it stays readable and copyable.

```text
Scene S01 — [start/end estimate; timing status]
Purpose: [one learner question]
Narration: [verbatim Hindi/Hinglish]
Claims: [source-backed claim IDs or illustrative tag]
Component: [C01–C07]
Visual: [objects, labels, action order, hold]
Meme: [primary reference / original alternative / selected option, or NONE]
Cue: [same-scene exact narration quote; occurrence; estimated/measured placement]
Audio: [voice continues or explicit pause; sound source]
Assets/jobs: [IDs]
Outstanding: [only items that actually block this scene]
```

### Meme decisions: reasons instead of a score

Require four separate answers:

- **Meaning:** does the reference express this scene's specific contradiction?
- **Clarity:** can this audience understand the caption without a second explanation?
- **Timing:** can it land without covering a definition or competing with narration?
- **Production:** is the selected asset available, or is there a concrete creation/acquisition step?

If the first three fail, change the gag or use NONE. If only production is unresolved, retain the creative recommendation and name a production substitute. Audience familiarity is a hypothesis until tested. Avoid describing a reference as trending without current evidence.

The learning-research rationale and its limits are in [SOURCE_AND_EVALUATION.md](SOURCE_AND_EVALUATION.md#learning-research-and-the-meme-policy). Relevance is a production criterion here, not a claim that a chosen meme will improve engagement.

## Meme catalog and source handling

The references below identify a format or candidate clip. They are not a supplied or licensed media collection. M01/M02 were rechecked in search results; footage was not played and source timecodes remain unverified. The context pages help identify meanings; they are not primary technical evidence or reuse permission.

| ID | Candidate | Appropriate situation | Reference / original production |
| --- | --- | --- | --- |
| M01 | Control Uday Control | Repeated failures or escalating retry frustration | [Shemaroo PrimeScreen reference](https://www.youtube.com/watch?v=rAfPxa-MJRY); original option: your own restrained reaction after checking a retry counter |
| M02 | 25 din me paisa double | Mocking a clearly identified implausible promise | [Shemaroo Shorties reference](https://www.youtube.com/watch?v=06vnHXgL3Xs); original option: an original promise card flips to its conditions |
| M03 | This Is Fine | Visible failures coexist with a calm status report | [Context](https://knowyourmeme.com/memes/this-is-fine/); original option: your own character deliberately turns away from a growing error counter, using different artwork and staging |
| M04 | Two Buttons | Two genuinely competing choices in this specific situation | [Context](https://knowyourmeme.com/memes/daily-struggle-two-buttons); original option: a balancing scale. Do not invent a universal latency-versus-quality trade-off |
| M05 | Confused Math Lady | Momentary confusion about measures, followed immediately by clarification | [Context](https://knowyourmeme.com/memes/confused-math-lady); original option: your own reaction with the two actual metric labels |
| M06 | Is This a Pigeon? | A category error or confident misidentification | [Context](https://knowyourmeme.com/memes/is-this-a-pigeon/); original option: distinct states for claim, attempt, and confirmed outcome |
| M07 | Success banner / failed outcome — original | Claimed completion contradicts the shown result | Make a new status panel and empty result box; caption specific to the scene |
| M08 | Confidence vs evidence — original | Certainty exceeds demonstrated evidence | Original approval stamp beside blank evidence; avoid inventing a numeric confidence measurement |
| M09 | One more framework — original | Added complexity leaves the demonstrated cause unchanged | New boxes obscure an original disconnected wire illustration |
| M10 | Bill arrives — original | Resource costs are being overlooked | Original receipt unrolls; label figures illustrative unless measured and sourced |

For a new Hindi reference, search the exact dialogue plus the known official distributor/channel, verify the title/context, inspect the scene when possible, and record the actual source in/out point only after playback. If identity or meaning cannot be verified, return the discovery query and select a usable alternative. Never invent an official upload URL.

Three independent statuses belong in every selected external asset record: reference verification, asset availability, and reuse review. Credit, educational purpose, and a short duration do not by themselves grant permission. [S8]

## Where to create or obtain each animation

### Precise technical explanation

**Tool:** Manim Community. **Where:** local Python project; documentation [S1]. **AI's role:** create or adapt the animation code after specifying the objects and the real/illustrative data. **Reuse:** the component contract, labels, and input data change; the layout logic stays fixed.

For voice-driven Manim work, the official documentation points to the Voiceover plugin. Its bookmarks can trigger animations at words, and its duration tracking can coordinate a scene with speech. Use bookmarks only where the speech service/alignment supports them and verify Hindi timing; manual cue marking in the editor remains the fallback. Plugin support is not proof that your installed version or every speech backend works. [S2]

### Generated metaphor or original reaction

**Primary:** create the first frame with ChatGPT image generation, then Runway Image to Video. Runway describes using the image for the shot's appearance and a prompt for motion. **Alternative:** Firefly image-guided video when that is the available account. [S4, S5]

Every job includes two copyable prompts, the actual first-frame asset ID, one central action, the intended duration, and an editor-added label list. Keep precise diagrams, numbers, and captions outside the generated footage. This is a production recommendation, not a guarantee that a model can never render them.

Record the actual model/duration/frame rate offered in your account; do not hardcode a capability from another model or interface. A simple still with an animated label is the fallback. Do not assume a fixed character description alone will preserve identity between shots.

### Simple motion and real behaviour

**Cards, comparison panels, labels and reactions:** Resolve; Fusion for the compositing that requires it. Blackmagic supplies official training and example project files. [S6]

**Tool/API execution:** your controlled recording with synthetic or approved data. Show the actual observed result. If you make a mockup, keep its illustrative label visible.

**Optional later automation:** Remotion supports data-driven video compositions. Its parameterized structure can use the same scene/asset records; integration and applicable licensing still need implementation and review. Do not introduce it as a dependency for using this planning template. [S7]

## A complete short example

The companion `examples/agent_completion.json` contains the full 60-second planning fixture. It is deliberately a fictional demonstration, with no claim about a named agent or product. Its three tool routes are assumptions for illustration, not verified installations on Toni's computer. Its visual tasks and reference alternatives are explicit; media is still planned.

### S01 — problem and first reaction, estimated 00:00–00:10

**Narration:** “Agent bola: email bhej diya. Recipient ka inbox? Khaali. Message bada confident tha.”

**Visual:** C01. Left, a new illustrative chat panel says “Email sent”. Right, a new illustrative inbox is empty. Label “Illustrative demo”.

**Named meme recommendation:** M06, Is This a Pigeon?, because the category error is treating a claim as confirmed execution. Suggested labels: “Completion claim” and “Confirmed action?”. Context reference is in the catalog; asset and reuse are unresolved.

**Original alternative and selected production option:** M07, a newly designed “DONE” stamp beside an empty outbox. Caption: “काम हुआ… किस universe में?” The editor may rewrite this line after the voice read; no audience preference has been established.

**Exact cue:** after “Khaali.”, first occurrence in S01. Estimated scene-relative frame 150 at 24fps. Display for 36 frames. Voice pauses during frames [150,186); these 1.5 seconds are already inside the ten-second scene. Resume the final sentence, then cut to the trace. These numbers are provisional until a recorded read supplies the true anchor.

**Assets/jobs:** AS01/J01 for the problem panels; AS08/J08 for the reaction. No movie audio is needed. Use silence or an original/approved click.

### S02 — execution trace, estimated 00:10–00:24

**Narration:** “Naye demo ka trace dekho. Agent ne email tool call ki. Tool ne error diya. Final reply phir bhi tha: sent.”

**Visual:** C02, Manim job J02. Agent and Email tool appear; request arrow moves toward the tool; an Error result comes back; a separate final-message panel says Sent. Keep the error and claim visibly separate.

**Action allocation:** [0,72) frames reveal boxes; [72,168) request; [168,240) return Error; [240,288) final claim; [288,336) hold contradiction. This is the illustrative animation specification, not a rendered test.

**Meme:** NONE. The viewer needs to follow the state changes.

### S03 — cafe metaphor, estimated 00:24–00:34

**Narration:** “Jaise waiter ne order likha, aur bol diya: khana serve ho gaya. Table abhi bhi khaali hai.”

**First-frame image prompt:**

> Original flat editorial illustration, 16:9. A waiter in a teal apron stands at the left with a blank order card and a rubber stamp. An empty cafe table occupies the right half. Charcoal and amber palette, clean silhouettes, unbranded objects, plain surfaces. Space above the table for editor-added labels.

**Runway image-to-video motion prompt:**

> The waiter stamps the order card once and gestures proudly toward the empty table. The table stays empty. The camera remains still. One continuous shot.

**Create in order:** AS07 first-frame image → review it → AS03 video → add “Order recorded”, “Meal served?” and “Visual metaphor” in the editor. Select an available short duration, then trim or hold to the measured scene length. No perfect model timing is assumed.

**Acceptance:** the table stays empty; the action reads clearly; labels are composited correctly; this is visibly a metaphor. **Fallback:** use AS07 as a still, animate an editor-made stamp, then highlight the table. Switch the selected job to the editor route if Runway is unavailable or the retry cap is reached.

### Remaining example scenes

- **S04, 00:34–00:42:** “Order note karna aur khana serve hona, alag events hain. Completion ka claim inhe ek nahi bana deta.” C03 comparison; tick the order-recorded indicator only. No meme.
- **S05, 00:42–00:52:** “Agent ke liye bhi alag dekho: call attempt hui? Tool response kya tha? Aur expected result actually mila?” C02 with three distinct checks. In this fictional case: attempted, error, outcome unconfirmed. No meme.
- **S06, 00:52–01:00:** “Final answer bhi dekho. Execution bhi dekho. Dono se samjho: kaam hua, ya sirf bola gaya?” C07 takeaway. No additional reaction.

The example needs a spoken read; the checker only establishes that its estimated scene frames total 1,440. All media, service access, font behaviour, and comic timing remain untested.

## Timing and revision rules that prevent rework

Use one project frame rate, integer scene durations, and scene-relative cues. The end frame is exclusive. Source-video seconds are separate from edit-timeline frames. Record both when a real clip is acquired.

Before measuring the voice, every placement says **estimated**. After recording, record speech duration excluding explicit reaction holds; place measured anchor markers on the timeline and ensure the voice plus holds fits. If the scene needs more time, revise its duration and later positions; never squeeze an important definition just to preserve a draft timecode.

| Change | Review/rebuild | Retain |
| --- | --- | --- |
| A caption | That text graphic; legibility and cue check | Voice and unrelated media |
| A narration sentence | That scene's voice, hash, anchors, captions, dependent animation timing | Other scene IDs/assets |
| Voice delivery only | Measured durations and affected timing | Script and reusable layouts |
| A factual claim or source | Affected narration, visual data and source card | Unrelated scenes |
| A meme asset | Its crop, caption, audio, cue and reuse record | Mechanism scenes |
| A provider becomes unavailable | Select the specified fallback, update its job and timing | Approved stills and other jobs |

Retain the previous scene revision until the replacement is reviewed. Keep a short change list so an editor can tell which files are current.

## The handoff and its checks

The readable output is the scene-card package. For optional validation, ask the assistant to fill the supplied example JSON shape with your episode's data and run:

```bash
python validate_plan.py my_episode.json
```

Python 3.10+; standard library only. This command checks existing plan data. It does not create scripts, choose memes, call services, or render video.

The JSON keeps `sources`, `claims`, `assets`, `jobs`, and `scenes` as separate ID-linked records. A scene stores exact narration plus its SHA-256 hash, a component, visual asset, voice timing status, pause windows, and meme cues. Cue anchors have a quote and occurrence number. A meme's `reference_candidate` is separate from its selected `catalog_id` and `asset_id`; its `alternative` describes the original option. Jobs store selected routes, modes, inputs, prompts, acceptance checks, and generation fallback instructions.

The checker catches missing references, stale narration hashes, invalid or out-of-range cues, absent pause windows, overflowing measured speech, cyclic asset dependencies, unavailable tools, excess selected generated clips, missing prompts, and inconsistent review status. It checks that factual-claim metadata references an opened primary source. It cannot establish that the source really supports the claim or was actually opened.

Stages mean:

- **draft:** decisions remain incomplete.
- **plan_complete:** the script, cues, job instructions, and dependencies are specified. Media can still be uncreated; services can still require confirmation.
- **rough_cut_reviewed:** media and voice are supplied and reviewed, and review evidence is recorded. This is not a publication or monetisation guarantee.

`structural_valid: true` is never shorthand for “ready to publish”. The checker separately lists assembly blockers. Complete those through actual production and review rather than changing flags to silence the report.

### Review record

See [SOURCE_AND_EVALUATION.md](SOURCE_AND_EVALUATION.md) for the exact checks performed, remaining limits, and the generated [validation report](validation_report.json). The report covers hand-authored planning fixtures and deterministic structural checks. It does not establish model recommendation quality, rendered-media quality, or audience performance.

## What still needs a real pilot

1. A 60–90-second episode with your actual Hindi delivery, measured cues, and a rough cut.
2. Installation/font/export checks in your chosen editor and Manim environment.
3. Playback and acquisition of any external meme footage selected for use; account limits for a paid generation route.
4. Review of generated shots for unwanted objects, inconsistent characters, and misleading metaphors.
5. Audience feedback on humour and pacing. This template's recommendations are editorial hypotheses.

After one pilot, save the approved layouts/assets/profile and feed the measured timings back into the template. Future episodes should reuse those decisions. New subject matter will still require source checking and creative judgment.

## Authoritative capability references

Checked 22 November 2026. The descriptions here are intentionally limited to the capabilities relevant to this workflow; no plan availability, model quality, or engagement performance is inferred.

- **S1 — Manim text and installed fonts:** https://docs.manim.community/en/stable/guides/using_text.html
- **S2 — Manim Voiceover timing/bookmarks:** https://voiceover.manim.community/en/stable/quickstart.html
- **S3 — Noto Devanagari project:** https://github.com/notofonts/devanagari
- **S4 — Runway image-to-video prompting:** https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide
- **S5 — Adobe Firefly image-guided generation:** https://helpx.adobe.com/firefly/web/work-with-audio-and-video/work-with-video/generate-videos-using-images.html
- **S6 — Blackmagic official Resolve/Fusion training:** https://www.blackmagicdesign.com/products/davinciresolve/training
- **S7 — Remotion parameterized video:** https://www.remotion.dev/docs/parameterized-rendering
- **S8 — YouTube copyright myths:** https://support.google.com/youtube/answer/2797449

Meme context links are identified in the catalog. The reference video's playback could not previously be inspected reliably; this template makes no claim to reproduce its shot-by-shot editing or exact production stack.
