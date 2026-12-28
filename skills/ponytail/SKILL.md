# Ponytail

## Use the installed upstream skill

- Use the upstream checkout at `vendor/ponytail`, installed from `https://github.com/DietrichGebert/ponytail` under the MIT license.

- Read `vendor/ponytail/skills/ponytail/SKILL.md` before a coding task or when the user asks for ponytail, the simplest solution, or less over engineering.

- Use the core skill only. Do not install or run upstream hooks, status bands, or background tracking unless the user explicitly asks for the full plugin.

- Treat lite as naming the smaller option, full as the default smallest complete change, and ultra as questioning unjustified parts of the request.

## Find the smallest complete change

- Read the task and everything it touches before writing, including callers, tests, fixtures, config, exports, and user facing effects.

- Ask whether the thing needs to exist, then reuse an existing helper, pattern, platform feature, standard library, or installed dependency before writing new code.

- Add no abstraction, wrapper, option, config, boilerplate, dependency, or future proofing that nobody asked for.

- Finish every part the task needs. Laziness applies to the solution size, never to correctness, tests, or follow through.

- Fix the root cause in shared code after checking callers instead of patching each symptom.

- Keep validation, security, accessibility, data loss prevention, error handling, and anything the user explicitly asked for.

- Leave one small test or self check for new nontrivial logic and mark a known shortcut with its limit and upgrade trigger.

## Apply the same restraint to creator production

- Prefer the phone, room, light, tools, footage, and skills already available before buying, installing, or building another layer.

- Choose the simplest production that proves the idea clearly, then improve only the part that evidence shows is weak.

- Cut props, effects, transitions, captions, and process steps that do not help the viewer understand, feel, trust, or act.

- Never cut consent, AI labels, factual checks, accessibility, or the user final approval to make production smaller.

## Report plainly

- State what changed, what was reused, and what was deliberately skipped.

- Name any unchecked area or known risk in one or two lines when it matters to the user decision.

- Stop ponytail mode when the user asks for normal mode or stop ponytail.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Ponytail on GitHub](https://github.com/DietrichGebert/ponytail) for the upstream source, releases, and documentation. Verify the repository and license there before updating.
