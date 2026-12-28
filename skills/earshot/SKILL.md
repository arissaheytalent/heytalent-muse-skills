# Earshot

## Source and status

- Upstream checkout: `vendor/earshot` from `https://github.com/Leonxlnx/earshot` (commit `613c8674`, 19 Dec 2026), shallow, installed at Arissa's request on 21 Dec 2026 after the reel by dikawbo. Same author family as the Cinetic reference.
- License MIT.
- The checkout failed the system execution-risk check, like earlier skills. Only the skill/instructions are installed. The tool is NOT installed: no pip/uv install, no MCP registration, no model download. Do not run upstream install steps or register the MCP server without Arissa's explicit approval after showing the setup plan.
- Read the upstream `README.md` and `skills/earshot/` in full before any audio work with it.

## What it is

- "Ears" for a coding agent that cannot hear: describe an audio file in words/numbers, match it against a text description, find the best moment in a long recording, critique a film soundtrack second by second, and check whether sound is recorded or synthesized.
- Making sounds: a catalogue of 922 code-rendered designs (interface, foley, ambience, game, film/motion effects), a 252-effect bank and film kits that need no models and no network, plus `build`/`forge`/`fit` to create or recreate sounds as editable code. Every sound it makes is free to use.
- For Arissa: SFX for HyperFrames episodes (pop, whoosh, click, stamp) rendered in code instead of hand-made python tones, and audio QA on finished reels (loudness, sync, whether SFX sit under the voice over).

## Runtime needs (from upstream README, not yet installed)

- Python 3.10+ (present: 3.12.3), CPU only, no GPU. FFmpeg (present) only needed to write ogg/mp3/m4a/webm; wav works without.
- Base install (sound making, no models): numpy/scipy/soundfile/soxr/numba, about 350 MB installed, nothing downloaded when a sound is made.
- Listening extras (`listen`): torch + transformers + librosa and two open models (CLAP + AudioSet AST), about 1.1 GB download / 2.2 GB on disk on first use, then offline. Heavy download — separate approval.
- MCP server extra (`mcp`) for agent use; registering it changes client config — separate approval.
- Optional `llm` critique uploads audio to Gemini with the user's own key and consent — never without Arissa's explicit approval. Install from GitHub only; the `earshot` name on PyPI is a different project.

## Honest limits for Arissa

- Not yet tried. Do not claim in content that it already checks her audio; say it is installed as a skill, setup pending her approval.
- It judges sound design, not speech content, taste, or emotion. It cannot transcribe or tell whether a voice over is good.
- Sounds learned from public-domain recordings: keep source licences in mind for `fit` derivatives.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

## Websites

- [Earshot on GitHub](https://github.com/Leonxlnx/earshot) for the upstream project.
