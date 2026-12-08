# TRStyle — Claude Lag Gaye Re Bhaiya

Independent Hindi/Hinglish technical comedy and solo-creator production pack. Version 1.0, 2026-12-04. Maintainer: Toni Ramchandani.

**Creative contract:** real narrator voice, selective on-camera presence, original absurd historical cold opens, reaction memes with exact cues, rigorous technical teaching, real demonstrations. Comedy is punctuation, not a substitute for explanation. No recurring fictional sitcom cast required. No generic "hello friends" openings.

## Start here
1. [Production checklist](PRODUCTION_CHECKLIST.md) — one-time setup and per-episode execution.
2. [Portable Agent Skill](skills/trstyle/SKILL.md) — copy the entire trstyle folder to the supported agent's skills directory; it is self-contained for writing/planning.
3. [Creative direction and invocation prompts](skills/trstyle/references/creative-direction.md).
4. [Meme and media acquisition](skills/trstyle/references/meme-workflow.md).
5. [Complete pilot screenplay](examples/claude-skills-pilot.md) — original sample, not a full course; the owner's tutorial is pending.
6. [Episode handoff template](templates/episode-handoff.md) — use to transfer approved script, recording and media status to the renderer.

## Relationship to existing packs
TRStyle owns creative voice and recording strategy. [bycloudTypes](../bycloudTypes/README.md) remains the canonical machine-readable scene and timing contract, animation component specs, seed catalog and validator. Use its existing example JSON and schema conventions, not an incompatible invented format. [Editorial Master Playbook](../TECHNICAL_ARTICLE_MASTER_PLAYBOOK_v1_0.md) governs evidence and technical quality. When using a standalone copy of the Skill, attach those files as needed; never assume unavailable resources were loaded.

## Quick invocation
In a ChatGPT project attach the Skill and its references plus relevant bycloudTypes guide, example and editorial playbook. Ask: "Use TRStyle for [topic]. Source: [files/links]. Plan the series but write only episode 1. My voice and selective face-camera. Deliver exact spoken narration, visual/meme cues, source register, recording checklist and render handoff. Stop for approval before creating assets."

In Work use the same prompt plus a requested output folder. In Codex use a local project and explicitly ask for the trstyle Skill. Remotion's official Codex plugin or its Agent Skills can handle code-based animation. Do not assume a Skill installs runtime software or grants access to local files.

## Status
Documentation and an estimated pilot, not a shipped renderer, installed plugin, completed video, verified asset licence or tested Windows pipeline. Review third-party executable code and pin versions before installation. No media copied from film/TV, no private source code or company information. No upload to YouTube without separate approval.
