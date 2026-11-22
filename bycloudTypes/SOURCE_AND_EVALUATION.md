# Sources and evaluation

Reviewed 22 November 2026. This file separates documented capabilities, research findings, editorial choices and tests actually executed.

## Reference and supplied material

- Reference video: https://www.youtube.com/watch?v=w-VsGPEivyU . The earlier review accessed its page, description and transcript. Continuous visual playback was unreliable. There is no claim here to reproduce its cuts, pacing, complete toolchain or unpublished production process.
- Starting artifacts: the supplied Hindi AI video production template v2.0 and its reviewed kit. Their planning content, examples and checker form the baseline for this repository pack.
- `bycloudTypes` is a user-chosen project name. No affiliation, endorsement, copied narration, screenshots, movie clips, or third-party artwork is included.

## Capability and reference sources

| Source | What it supports | Limit |
| --- | --- | --- |
| [Manim text guide](https://docs.manim.community/en/stable/guides/using_text.html) | Pango text classes and installed-font discovery | Does not establish successful Hindi rendering in the user's environment |
| [Manim Voiceover quickstart](https://voiceover.manim.community/en/stable/quickstart.html) | Speech duration tracking and word bookmarks | Backend compatibility and Hindi alignment still need testing |
| [Noto Devanagari](https://github.com/notofonts/devanagari) | Font project used by the proposed typography profile | Font selection is a proposal, not a verified installation |
| [Runway image-to-video guide](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide) | Image-guided generation and motion-focused prompts | Does not guarantee the requested action, consistency, account access or output timing |
| [Firefly image-guided video](https://helpx.adobe.com/firefly/web/work-with-audio-and-video/work-with-video/generate-videos-using-images.html) | First-frame image workflow | Controls and availability depend on model/account/interface |
| [Blackmagic official training](https://www.blackmagicdesign.com/products/davinciresolve/training) | Editing, audio and Fusion/compositing learning resources | No Resolve template or rendered project was tested here |
| [Remotion parameterized video](https://www.remotion.dev/docs/parameterized-rendering) | Optional future data-driven compositions | No Remotion integration is included |
| [YouTube copyright guidance](https://support.google.com/youtube/answer/2797449) | Attribution and short duration do not automatically provide reuse rights | The pack makes no case-specific legal determination |

These sources were checked during the supplied-artifact review; the Manim text/Voiceover, Runway and Firefly guidance were checked again for this repository revision. No specific current price, model quality ranking or credit allowance is asserted.

## Learning research and the meme policy

Sundararajan, N., and Adesope, O. (2020). *Keep it Coherent: A Meta-Analysis of the Seductive Details Effect*. Educational Psychology Review, 32, 707–734. [Publisher record](https://link.springer.com/article/10.1007/s10648-020-09522-4), DOI: 10.1007/s10648-020-09522-4.

The publisher abstract reports that interesting but irrelevant details can hinder learning, with effects varying by context and study design. The accessible abstract/metadata were read; the full subscription article was not reviewed. No numerical effect size is asserted.

**Our inference:** require a joke to serve the explanation and allow NONE during a dense mechanism. This paper does not establish the best meme frequency, retention lift, or audience response for Hindi YouTube explainers. Those require a pilot and audience evidence.

## Changes from the supplied kit

- Added repository navigation, a usable quick-start, revision prompts and this source record.
- Kept the guide self-contained while moving prior conversation-specific review history out of its working instructions.
- Preserved the example scripts, IDs and source-versus-production distinctions.
- Required an explicit mode on production jobs and a first-frame dependency for image-to-video.
- Added checks for overlapping reactions, zero-duration measured speech, nonportable absolute asset paths, and opened-context claims without a reference URL.
- Added regression and CLI checks for these failure cases. The JSON format remains version 2.0; the guide is version 2.1 and the added checks tighten existing documented requirements.

## Tests and limits

The actual test count and results are generated in [validation_report.json](validation_report.json). Run `python -m unittest -v test_validator` from this directory to reproduce them. The report includes the three shipped hand-authored planning fixtures and their unresolved assembly blockers.

The checks test reference consistency and arithmetic. The claim-source check validates metadata only. They are not independent model runs, a review of generated footage, real Hindi voice alignment, or an evaluation of comic timing. No media was rendered during this repository review.

A final 60–90-second pilot still needs actual narration, confirmed tools/fonts, created or acquired media, source-clip playback where used, and rough-cut review. Audience response remains unmeasured. That production work is episode-specific; the reusable planning format and component contracts can remain stable.
