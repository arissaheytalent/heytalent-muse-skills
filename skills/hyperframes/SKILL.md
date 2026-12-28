# HyperFrames

## Use the installed upstream skills

- Use the checkout at `vendor/hyperframes`, installed from `https://github.com/heygen-com/hyperframes`.

- Read `vendor/hyperframes/skills/hyperframes/SKILL.md` first for any HyperFrames video work, then read the matching upstream skill and references in full.

- Route CLI work to hyperframes-cli, reusable components to hyperframes-registry, presenter or media work to media-use, decks to slideshow, Figma work to figma, Remotion conversion to remotion-to-hyperframes, style matching to style-sampling, and video remake analysis to reverse-any-video.

- Follow the upstream deterministic render contract: timed clips, one paused timeline per composition, no wall clock or unseeded randomness, no network fetches or timers, and media controlled by the timeline rather than play or seek calls.

## Privacy and account boundaries

- Do not send the upstream usage event or beacon unless the user explicitly agrees after being told what it sends.

- Do not read coding tool sign in files, check plan usage through an account, sign in, upload a project, use cloud rendering, deploy, or invoke a paid HeyGen service without explicit user approval for that action.

- Keep local preview and local rendering as the default when the user asks for a video.

- Install community or lazy skills only when the requested work needs them; explain any download, account, or paid step first.

## Build and verify

- Build only what the user asked for. Do not add voiceover, captions, music, or a new aspect ratio unless the request or source calls for them.

- Keep compositions editable in Studio with readable ids, authored timed elements, variables for copy and swappable media, and safe areas respected.

- Run the upstream doctor and check commands when the workflow calls for them, fix errors, and inspect snapshots before delivery.

- Render only after the user approves the preview, asks for the file, or explicitly asks for no stops.

- Check dimensions, duration, frame rate, audio, captions, safe areas, and the final file before delivery.

- Apply Ponytail restraint to scenes, effects, dependencies, and process steps that do not improve clarity, feeling, trust, or action.

- Label realistic AI media and preserve consent, factual checks, accessibility, and the user final approval.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [HyperFrames on GitHub](https://github.com/heygen-com/hyperframes) for the upstream project and skills.
