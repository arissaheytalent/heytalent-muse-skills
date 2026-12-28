# Remotion

## Use the official installed skills

- Use the upstream checkout at `vendor/remotion-skills`, installed from `https://github.com/remotion-dev/skills`.

- Read `vendor/remotion-skills/skills/remotion-best-practices/SKILL.md` first for any Remotion task and follow its router to the matching official skill.

- Read the selected upstream skill and its referenced files in full before scaffolding, editing markup, captioning, rendering, upgrading, or answering license questions.

- Preserve user edits made outside the conversation. Ask before overwriting a surprising change.

## Route the work

- Use remotion-create for a new project or composition and remotion-markup for React video markup.

- Use remotion-captions for captions, remotion-multimedia for browser media tasks, remotion-elements for reusable components, and remotion-maps for geographic video.

- Use remotion-studio for preview, remotion-render for export, remotion-docs for current APIs, remotion-license for licensing, and remotion-upgrade for version changes.

- Use remotion-saas only for Remotion powered applications, automation, Player, or server and cloud rendering architecture.

## Build and preview

- Inspect the target folder, including hidden files, before scaffolding. Never treat meaningful files such as environment files or Git data as disposable.

- Scaffold a new project only when the user asked for a video or project and no suitable Remotion project exists.

- Open Remotion Studio as soon as the project can run so the user can preview and steer changes.

- Verify the exact Studio URL and composition preview instead of assuming the server started.

- Keep markup editable in Studio by default and follow the official interactivity guidance.

- Apply Ponytail restraint to effects, dependencies, scenes, and process steps that do not improve clarity, feeling, trust, or action.

## Render and publish safely

- Render or export only when the user explicitly asks for a render, export, or MP4.

- Check duration, dimensions, frame rate, audio, captions, safe areas, and the final file before delivery.

- Label realistic AI media and preserve consent, factual checks, accessibility, and the user final approval.

- Check the current Remotion license before commercial or team use beyond the free terms.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Remotion Agent Skills on GitHub](https://github.com/remotion-dev/skills) for the official upstream skills and updates.

- [Remotion Agent Skills documentation](https://www.remotion.dev/docs/agents/skills) for current installation and usage guidance.
