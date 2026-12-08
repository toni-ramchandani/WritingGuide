# Meme discovery and reusable media library

Search for emotional meaning first (disbelief, overengineering, production failure, awkward silence, impossible promise), then exact Indian reference. Avoid arbitrary clip insertion. One reaction per beat. Search local catalog before web.

## Discovery sources (not clearance)
- Indian candidates: https://memekosh.com/ ; https://allindiamemes.com/ ; https://templates.meme/ ; https://memes.co.in/ ; https://indiamemes.com/
- GIF and still discovery: https://giphy.com/ ; https://tenor.com/ ; https://imgflip.com/memetemplates ; https://knowyourmeme.com/
- Audio and original stock: https://www.youtube.com/audiolibrary ; https://pixabay.com/sound-effects/ ; https://mixkit.co/ ; https://www.pexels.com/videos/ ; https://commons.wikimedia.org/ ; https://freesound.org/
- Official studio/distributor channels for context and exact source identification.

Check each site and asset at time of use. A free download, attribution or short excerpt is not reuse permission. Film, TV, politics and music clips require an actual rights decision; fair dealing/use is context-specific and platform claims can still happen. Never bypass DRM or site restrictions. Keep licence evidence and attribution where required. If rights unclear, block the asset and use an original reenactment or licensed alternative. Label synthetic scenes about real people as parody; never fabricate their actual dialogue. Do not commit downloaded copyrighted media to public GitHub.

## Asset record (CSV or JSON)
asset_id, local_path, type, tags, meaning, source_url, uploader, original_work, licence_status (unreviewed/cleared/blocked), licence_evidence, attribution, inspected, source_in_out (null unless inspected), clean_alternative, last_used_episode, sha256 (only measured).
Use relative paths in a private project. For repeat use, tag narrative function and mood. Initial catalog: use bycloudTypes/meme_catalog.json if available; do not overwrite it.

## Named sample searches
- Confident nonsense: "CID ACP Pradyuman angry disbelief reaction" (user-suggested wording is a dub concept, not verified dialogue); fallback: own face, deadpan "Source: trust me bro."
- Interrupt political tangent: "Amit Shah bas karo ho gaya reaction" (unverified reference); fallback: original red INTERRUPTED card and self-recorded "Bas, bas!"
- Overengineering: "Welcome Control Uday control"; fallback: own restrained exhale with retry counter.
- Broken production: original green SUCCESS stamp over real red test failure, no fabricated output.
- Awkward silence: licensed cricket sound, hold narration.
- Apple tree: original clearly labelled historical parody illustration (no fabricated authentic photograph).

## Retrieval prompt
"Read the approved script and local asset index. For each real comic turn, state its contradiction and return at most 2 named meme candidates plus 1 original fallback. Include exact same-scene quote and occurrence, duration estimate, audio hold, return cue, candidate page URL or unverified search phrase, source inspection and rights status. Do not choose unreviewed footage for final render. For no suitable joke select NONE."

Optional: inspect https://github.com/vdelaurenti/reaction-library (image/GIF tagging, verify MP4 support separately) and https://github.com/xevrion/claude-skill-meme-making (original meme generation). Start with JSON tags; no vector DB required. No auto-download or bulk scraping by default.
