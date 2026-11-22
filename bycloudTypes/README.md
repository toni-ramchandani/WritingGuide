# bycloudTypes

A reusable production-planning workflow for original Hindi/Hinglish technical videos: research-backed narration, precise explanation graphics, and memes chosen for the actual situation.

**Start with [the guide](BYCLOUD_TYPES_GUIDE.md).** You can use it by itself in an AI chat. Give the topic, sources/draft, and desired length. It returns script and scene cards, named meme candidates, exact insertion cues, animation jobs, generation prompts, and remaining production work.

## Quick start

Attach `BYCLOUD_TYPES_GUIDE.md`, then paste:

```text
Use bycloudTypes.
Topic: [topic]
Sources or draft: [links/attachments]
Video length: [minutes]

Return Hindi/Hinglish narration, scene cards, named meme recommendations
with source references and exact narration anchors, and animation jobs
with a tool, mode, prompts, acceptance checks, and fallback.
```

Record the narration after reviewing the script, then create the selected assets and assemble the edit. Replace estimated timings with the recorded voice's timings. Preserve approved assets and stable scene IDs between revisions.

## Files

| File | Purpose |
| --- | --- |
| [BYCLOUD_TYPES_GUIDE.md](BYCLOUD_TYPES_GUIDE.md) | Complete workflow, channel profile, scene cards, meme selection and animation routing |
| [WRITING_PROMPT.md](WRITING_PROMPT.md) | Short invocation and revision prompts |
| [REVIEW_CHECKLIST.md](REVIEW_CHECKLIST.md) | Checks for the plan and the actual rough cut |
| [SOURCE_AND_EVALUATION.md](SOURCE_AND_EVALUATION.md) | Primary sources, provenance, actual verification and remaining limits |
| [component_specs.json](component_specs.json) | Seven proposed reusable layouts; specifications rather than editor macros |
| [meme_catalog.json](meme_catalog.json) | Starting references and original alternatives; no media or reuse permission |
| [examples/agent_completion.json](examples/agent_completion.json) | Complete estimated 60-second planning example |
| [examples/cost.json](examples/cost.json) | Illustrative resource-cost joke, without vendor pricing claims |
| [examples/no_meme.json](examples/no_meme.json) | Explanation with a deliberate NONE decision |
| [validate_plan.py](validate_plan.py) | Optional consistency checker; Python 3.10+, standard library only |
| [test_validator.py](test_validator.py) | Failure-oriented regression and CLI checks |
| [validation_report.json](validation_report.json) | Results generated from the shipped plans and tests |

## Optional checks

From this directory:

```bash
python validate_plan.py examples/agent_completion.json
python -m unittest -v test_validator
```

Exit 0 means structural checks passed; read `assembly_blockers` separately. Exit 1 means a plan error; exit 2 means unreadable or invalid input. The supplied examples deliberately have estimated narration and uncreated media.

Local media paths are relative to the episode JSON's directory. Copy a plan to your episode project directory before filling its asset paths. A planning-stage hash is a revision fingerprint, not proof that cues align to audio.

## Scope

This pack produces planning instructions. It does not supply a video renderer, a Resolve project, generated clips, or cleared film footage. Tests establish structural consistency, not factual truth, humour, visual quality or audience response.

The name `bycloudTypes` identifies Toni's independent workflow inspired by a reference explainer. It does not claim endorsement, affiliation, exact imitation, or access to bycloud's production methods. See [the provenance note](SOURCE_AND_EVALUATION.md#reference-and-supplied-material).
