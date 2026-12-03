# TRStyle creative direction

## Voice and pacing
One narrator, not a four-person sitcom. Deadpan Hindi/Hinglish, Indian engineering and corporate satire, sharp self-deprecation, original visual gags and misdirection. Technical terms remain English. Read aloud; replace essay-like lines with speech. Profanity only when context earns it; keep a clean alternate edit for broad audiences/monetization. Don't turn humour into insults against protected groups or false allegations about real people. Political reaction references are contextual parody, not genuine speech about the topic.

Cold open: absurd premise (clearly labelled spoof), interruption, escalation, theme sting "Claude lag gaye re bhaiya", then a specific learning promise. Vary future openings. Do not repeat the apple joke every time. Use callbacks to earlier setup, not disconnected meme quotas. Preserve the natural awkward silence. During dense mechanisms, explain uninterrupted; let jokes follow conceptual closure. Show proof before conclusions.

## Recording plan
- Voice: use own microphone, quiet room, WAV PCM 48 kHz if available, consistent gain, peak headroom, record separate 20–60 second blocks named S01_take01.wav. Keep raw files and select takes in manifest. Capture room tone. Do not auto-trim intentional pauses.
- Face: shoot hook, major reveal, personal verdict and end question as separate clips; only when face adds something. Match framing/lighting across sessions. Capture 1080p at chosen consistent FPS. No AI avatar.
- Screen: OBS captures actual isolated tutorial workspace, legible terminal/IDE, hide secrets, accounts, work data and notifications. Run demo in advance. Record one task per take; no simulated successful result.
- Canonical captions: approved Roman Hinglish; ASR (e.g. faster-whisper) for draft timing, manually reconcile words, names, timings and swear-word treatment. Label uncertainty. Preserve pronunciation guide (Claude = Klaud, MCP = individual letters).

## Scene format
ID; purpose; verbatim narrator text; mode (voice/face/screen); claims; on-screen text; visual job; cut/transition; meme candidate and exact cue (quote + occurrence); original fallback; planned hold; music/SFX source; output file; estimate vs measured timing; status.
Use exact shot-specific prompts only where generation adds value. Prefer existing animation templates: historical image zoom, reaction cut, title sting, code reveal, mechanism diagram, screen callout. Return to same diagram state after interruption.

## Prompt: screenplay
"Use TRStyle. Topic [topic]; supplied source [files]; target [minutes]. First establish technical promise, verified evidence and episode dependencies. Write only episode [n]. Use original historical spoof or other hook, deadpan Roman Hinglish, organic Indian reactions, exact spoken text, intentional pauses and callbacks. I record my own voice and appear intermittently; select face-camera only for meaningful moments. Include real demo steps, meme research jobs and clean alternatives. Do not rush through mechanism. Stop before generating assets."

## Prompt: director/revision
"Review this approved TRStyle script as a technical reviewer and comedy editor. Identify unsupported claims, missed prerequisites, artificial dialogue, forced memes, repeated jokes, pacing breaks and production blockers. Return exact old-to-new replacements with rationale, keeping stable IDs. Preserve approved scenes and assets. No fabricated footage or measurements."

## Prompt: render
"Use installed Remotion guidance. Read the approved handoff and actual recordings, inspect duration and asset availability. Build/reuse minimal compositions for the six approved scene types. Use measured WAV duration and marked holds, preserve original media, do not substitute simulated screen demos. Produce a preview of one scene, then rough cut only after inspection. Report commands, actual output paths, timings, failed checks and remaining manual Resolve adjustments. Do not publish or upload."
