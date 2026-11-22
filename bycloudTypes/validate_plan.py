"""Validate a video plan's references and timing; does not validate its truth or humour.

Usage: python validate_plan.py examples/agent_completion.json
No third-party dependencies. Exit 1 means a structural error, 2 an input error.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


COMPONENTS = {f"C{i:02d}" for i in range(1, 8)}
ROUTES = {"editor", "manim", "image_generation", "image_to_video", "capture"}


def script_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def validate(plan: Any, base: Path | None = None) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    blockers: list[str] = []

    def check(ok: bool, message: str) -> bool:
        if not ok:
            errors.append(message)
        return ok

    def integer(value: Any, minimum: int = 0) -> bool:
        return type(value) is int and value >= minimum

    def nonempty(value: Any) -> bool:
        return isinstance(value, str) and bool(value.strip())

    def http_url(value: Any) -> bool:
        if not isinstance(value, str):
            return False
        try:
            u = urlparse(value)
            return u.scheme == "https" and bool(u.netloc)
        except ValueError:
            return False

    if not isinstance(plan, dict):
        return {"structural_valid": False, "errors": ["plan must be an object"],
                "warnings": [], "assembly_blockers": [], "limits": "No media or editorial review performed."}

    def index(name: str) -> dict[str, dict[str, Any]]:
        rows = plan.get(name)
        if not check(isinstance(rows, list), f"{name}: expected array"):
            return {}
        out = {}
        for n, row in enumerate(rows):
            if not check(isinstance(row, dict), f"{name}[{n}]: expected object"):
                continue
            key = row.get("id")
            if not check(nonempty(key), f"{name}[{n}]: missing id"):
                continue
            check(key not in out, f"{name}: duplicate id {key}")
            out[key] = row
        return out

    check(plan.get("schema_version") == "2.0", "schema_version: expected 2.0")
    for key in ("episode_id", "script_revision", "title"):
        check(nonempty(plan.get(key)), f"{key}: required")
    fps = plan.get("fps")
    check(integer(fps, 1), "fps: expected positive integer")
    check(integer(plan.get("target_frames"), 1), "target_frames: expected positive integer")
    check(integer(plan.get("max_generated_clips")), "max_generated_clips: expected nonnegative integer")
    check(isinstance(plan.get("stage"), str) and plan["stage"] in {"draft", "plan_complete", "rough_cut_reviewed"}, "stage: invalid")
    tools = plan.get("tools", {})
    if not check(isinstance(tools, dict), "tools: expected object"):
        tools = {}
    for tool, status in tools.items():
        check(isinstance(status, str) and status in {"assumed", "confirmed", "unavailable"}, f"tools.{tool}: invalid status")

    sources, claims, assets, jobs, scenes = [index(x) for x in ("sources", "claims", "assets", "jobs", "scenes")]
    check(bool(scenes), "scenes: at least one scene required")
    for sid, source in sources.items():
        check(http_url(source.get("url")), f"{sid}: expected HTTPS reference URL")
        check(isinstance(source.get("verification"), str) and source["verification"] in {"opened", "search_only", "unverified"}, f"{sid}: invalid verification")
        check(isinstance(source.get("kind"), str) and source["kind"] in {"primary", "context"}, f"{sid}: invalid source kind")

    for cid, claim in claims.items():
        check(nonempty(claim.get("text")), f"{cid}: claim text required")
        kind = claim.get("kind")
        check(isinstance(kind, str) and kind in {"factual", "illustrative"}, f"{cid}: invalid claim kind")
        refs = claim.get("source_ids", [])
        if not check(isinstance(refs, list) and all(isinstance(x, str) for x in refs), f"{cid}: invalid source_ids"):
            refs = []
        for ref in refs:
            check(ref in sources, f"{cid}: unknown source {ref}")
        if kind == "factual":
            check(any(sources.get(x, {}).get("kind") == "primary" and
                      sources.get(x, {}).get("verification") == "opened" for x in refs),
                  f"{cid}: factual claim needs an opened primary source")

    for aid, asset in assets.items():
        check(isinstance(asset.get("status"), str) and asset["status"] in {"planned", "created", "reviewed"}, f"{aid}: invalid status")
        check(isinstance(asset.get("reuse"), str) and asset["reuse"] in {"unknown", "approved"}, f"{aid}: invalid reuse status")
        fallback = asset.get("fallback_id")
        check(fallback is None or (isinstance(fallback, str) and fallback in assets), f"{aid}: unknown fallback")
        seen = {aid}
        current = fallback
        while isinstance(current, str) and current in assets:
            if current in seen:
                errors.append(f"{aid}: cyclic fallback chain")
                break
            seen.add(current)
            current = assets[current].get("fallback_id")

    job_by_asset: dict[str, dict[str, Any]] = {}
    inputs_by_asset: dict[str, list[str]] = {}
    for jid, job in jobs.items():
        aid, route, tool = job.get("asset_id"), job.get("route"), job.get("tool")
        if not check(isinstance(aid, str) and aid in assets, f"{jid}: unknown asset_id"):
            continue
        check(aid not in job_by_asset, f"{jid}: multiple jobs for {aid}; assign separate asset IDs")
        job_by_asset[aid] = job
        check(isinstance(route, str) and route in ROUTES, f"{jid}: unknown route")
        check(isinstance(tool, str) and tool in tools, f"{jid}: undeclared tool")
        if isinstance(tool, str):
            check(tools.get(tool) != "unavailable", f"{jid}: selected tool unavailable; choose fallback route")
        check(nonempty(job.get("instruction")), f"{jid}: production instruction required")
        check(nonempty(job.get("mode")), f"{jid}: production mode required")
        check(nonempty(job.get("acceptance")), f"{jid}: acceptance check required")
        inputs = job.get("input_asset_ids", [])
        if not check(isinstance(inputs, list) and all(isinstance(x, str) for x in inputs), f"{jid}: invalid input_asset_ids"):
            inputs = []
        inputs_by_asset[aid] = inputs
        for ref in inputs:
            check(ref in assets, f"{jid}: missing input asset {ref}")
        if route == "image_to_video":
            check(bool(inputs), f"{jid}: image-to-video needs a first-frame input asset")
            check(nonempty(job.get("image_prompt")), f"{jid}: first-frame image prompt required")
            check(nonempty(job.get("motion_prompt")), f"{jid}: motion prompt required")
            check(nonempty(job.get("fallback_instruction")), f"{jid}: generation fallback required")
        if route == "image_generation":
            check(nonempty(job.get("image_prompt")), f"{jid}: image prompt required")

    active_assets: set[str] = set()
    total_frames = 0
    for sid, scene in scenes.items():
        duration, narration = scene.get("frames"), scene.get("narration")
        if not check(integer(duration, 1), f"{sid}: frames must be positive integer"):
            continue
        total_frames += duration
        if not check(isinstance(narration, str), f"{sid}: narration must be text"):
            continue
        check(scene.get("narration_sha256") == script_hash(narration), f"{sid}: stale narration hash; review cues after script edit")
        check(isinstance(scene.get("component"), str) and scene["component"] in COMPONENTS, f"{sid}: unknown component")
        claim_refs = scene.get("claim_ids", [])
        if not check(isinstance(claim_refs, list) and all(isinstance(x, str) for x in claim_refs), f"{sid}: invalid claim_ids"):
            claim_refs = []
        for ref in claim_refs:
            check(ref in claims, f"{sid}: missing claim {ref}")
        visual = scene.get("visual_asset_id")
        if check(isinstance(visual, str) and visual in assets, f"{sid}: missing visual asset"):
            active_assets.add(visual)

        holds = scene.get("pause_windows", [])
        valid_holds = []
        if not check(isinstance(holds, list), f"{sid}: pause_windows must be array"):
            holds = []
        for hold in holds:
            if not isinstance(hold, dict):
                errors.append(f"{sid}: invalid pause window")
                continue
            start, end = hold.get("start"), hold.get("end")
            if check(integer(start) and integer(end, 1) and start < end <= duration, f"{sid}: pause window out of bounds"):
                valid_holds.append((start, end))
        for a, b in zip(sorted(valid_holds), sorted(valid_holds)[1:]):
            check(a[1] <= b[0], f"{sid}: overlapping pause windows")
        voice = scene.get("voice", {})
        if not check(isinstance(voice, dict), f"{sid}: voice must be object"):
            voice = {}
        check(isinstance(voice.get("status"), str) and voice["status"] in {"estimated", "measured"}, f"{sid}: invalid voice status")
        if voice.get("status") == "measured":
            vf = voice.get("frames")
            if check(integer(vf, 1 if narration.strip() else 0), f"{sid}: measured voice needs a valid frame count"):
                check(vf + sum(y-x for x, y in valid_holds) <= duration,
                      f"{sid}: voice plus planned pauses exceeds scene")
        else:
            blockers.append(f"{sid}: voice and cue timings still estimated")

        memes = scene.get("memes")
        if not check(isinstance(memes, list), f"{sid}: memes must be array"):
            memes = []
        if not memes:
            check(nonempty(scene.get("no_meme_reason")), f"{sid}: explain NONE decision")
        reaction_windows = []
        for n, meme in enumerate(memes):
            tag = f"{sid}.meme[{n}]"
            if not check(isinstance(meme, dict), f"{tag}: expected object"):
                continue
            for field in ("catalog_id", "caption", "meaning", "alternative", "audio_mode"):
                check(nonempty(meme.get(field)), f"{tag}: {field} required")
            reference = meme.get("reference_candidate")
            if check(isinstance(reference, dict), f"{tag}: reference_candidate required separately from selected asset"):
                check(nonempty(reference.get("name")), f"{tag}: reference candidate name required")
                verification = reference.get("verification")
                check(isinstance(verification, str) and verification in {"opened_context", "search_only", "unverified", "original_brief"}, f"{tag}: invalid candidate verification")
                if verification == "opened_context":
                    check(http_url(reference.get("url")), f"{tag}: opened candidate needs a reference URL")
                elif verification != "original_brief":
                    check(http_url(reference.get("url")) or nonempty(reference.get("search_query")), f"{tag}: reference URL or unverified discovery query required")
            aid = meme.get("asset_id")
            if check(isinstance(aid, str) and aid in assets, f"{tag}: unknown asset"):
                active_assets.add(aid)
            cue = meme.get("cue", {})
            if not check(isinstance(cue, dict), f"{tag}: cue must be object"):
                continue
            quote, occurrence = cue.get("quote"), cue.get("occurrence")
            if check(nonempty(quote) and integer(occurrence, 1), f"{tag}: exact quote and occurrence required"):
                check(narration.count(quote) >= occurrence, f"{tag}: anchor quote/occurrence absent in this scene")
            start, length = cue.get("start_frame"), cue.get("frames")
            if not check(integer(start) and integer(length, 1) and start+length <= duration,
                         f"{tag}: cue out of scene bounds"):
                continue
            reaction_windows.append((start, start + length))
            if meme.get("audio_mode") == "pause_voice":
                check(any(a <= start and start+length <= b for a, b in valid_holds),
                      f"{tag}: paused reaction needs matching pause window")
            else:
                check(meme.get("audio_mode") == "voice_continues", f"{tag}: invalid audio_mode")
            anchor_frame = cue.get("measured_anchor_frame")
            if voice.get("status") == "measured":
                if check(integer(anchor_frame), f"{tag}: measured voice requires measured anchor"):
                    check(start >= anchor_frame, f"{tag}: reaction starts before its after-anchor")
        for a, b in zip(sorted(reaction_windows), sorted(reaction_windows)[1:]):
            check(a[1] <= b[0], f"{sid}: overlapping meme cues; use one primary reaction at a time")

    check(total_frames == plan.get("target_frames"), "timeline: scene frames do not sum to target_frames")
    # Follow input dependencies, including image inputs to generated clips.
    pending = list(active_assets)
    while pending:
        aid = pending.pop()
        for dep in inputs_by_asset.get(aid, []):
            if dep in assets and dep not in active_assets:
                active_assets.add(dep)
                pending.append(dep)
    # A job dependency loop prevents a production order from being constructed.
    def visit(aid: str, trail: set[str], completed: set[str]) -> None:
        if aid in trail:
            errors.append(f"{aid}: cyclic input dependency")
            return
        if aid in completed:
            return
        for dep in inputs_by_asset.get(aid, []):
            if dep in assets:
                visit(dep, trail | {aid}, completed)
        completed.add(aid)
    completed: set[str] = set()
    for aid in active_assets:
        visit(aid, set(), completed)

    generated = sum(job_by_asset.get(a, {}).get("route") == "image_to_video" for a in active_assets)
    if integer(plan.get("max_generated_clips")):
        check(generated <= plan["max_generated_clips"], "budget: selected generated clips exceed cap")
    for aid in sorted(active_assets):
        asset = assets[aid]
        if asset.get("status") == "planned":
            check(aid in job_by_asset, f"{aid}: planned selected asset has no creation job")
        if asset.get("status") != "reviewed":
            blockers.append(f"{aid}: media has not been reviewed")
        if asset.get("reuse") != "approved":
            blockers.append(f"{aid}: reuse decision unresolved")
        path = asset.get("path")
        if not isinstance(path, str) or not path:
            blockers.append(f"{aid}: media file not supplied")
        elif base is not None:
            if Path(path).is_absolute():
                errors.append(f"{aid}: media path must be relative to the project directory")
            candidate = (base / path).resolve()
            if not candidate.is_relative_to(base.resolve()):
                errors.append(f"{aid}: media path escapes project directory")
            elif not candidate.is_file():
                blockers.append(f"{aid}: media path does not exist")
        tool = job_by_asset.get(aid, {}).get("tool")
        if tool and tools.get(tool) != "confirmed":
            blockers.append(f"{aid}: tool {tool} availability unconfirmed")
    if plan.get("stage") == "rough_cut_reviewed":
        check(not blockers, "stage: rough_cut_reviewed conflicts with unresolved assembly blockers")
        check(nonempty(plan.get("review_evidence")), "stage: rough cut requires review evidence reference")
    if blockers:
        warnings.append("Plan structure can pass while media production remains incomplete.")
    return {"structural_valid": not errors, "errors": errors, "warnings": warnings,
            "assembly_blockers": sorted(set(blockers)), "scene_count": len(scenes),
            "selected_generated_clips": generated, "total_frames": total_frames,
            "limits": "Checks references and arithmetic only. Does not verify claims, URLs, permissions, semantic fit, audio alignment, visual quality, or humour."}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(json.dumps({"input_error": str(exc)}, ensure_ascii=False))
        return 2
    report = validate(plan, args.plan.parent)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["structural_valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
