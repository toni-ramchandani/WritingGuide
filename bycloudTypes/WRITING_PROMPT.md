# bycloudTypes prompts

Attach or load [BYCLOUD_TYPES_GUIDE.md](BYCLOUD_TYPES_GUIDE.md) first. Its master instructions are authoritative for this pack; these prompts only supply the episode inputs.

## New episode

```text
Use bycloudTypes and the attached source material.
Topic: [topic]
Audience: [audience; otherwise use the proposed profile]
Sources/draft: [links or attachments]
Target length: [minutes]
Available editor and generation services: [confirmed tools, or unknown]

Return the complete production plan: spoken Hindi/Hinglish script,
scene cards, named meme references and original alternatives,
exact same-scene insertion anchors, animation jobs with tool/mode,
first-frame and motion prompts where needed, assets, and blockers.
Verify real technical claims using primary sources. Mark estimates.
Do not claim a rendered or audience-tested result from a written plan.
```

## Revise an existing episode

```text
Use bycloudTypes with this existing plan and approved assets.
Requested change: [change]
Current script revision: [revision]

Keep unchanged scene IDs and approved media. Return changed scenes,
invalidated anchors, dependent timing/asset work, and the new revision.
Do not regenerate unrelated scenes. Distinguish estimated from measured timing.
```

## Produce machine-readable plan data

```text
Also use examples/agent_completion.json as the data contract and
fill it with this episode's content. Keep reference_candidate separate
from the selected meme asset. Use relative paths. Recompute narration
hashes from exact UTF-8 narration text with validate_plan.script_hash.
Run the checker where Python is available and report its actual output.
Otherwise state that validation was not executed.
```
