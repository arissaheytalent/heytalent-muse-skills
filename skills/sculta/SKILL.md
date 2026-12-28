# Sculta

## Use the installed upstream skill

- Use the checkout at `vendor/sculta`, installed from `https://github.com/wrong-nebula/sculta`.

- Read the upstream `SKILL.md` in full before modeling, and `docs/agent-setup.md` before any engine or MCP setup.

- Sculta evaluates Sculta-Pipe into watertight polyhedral geometry without a GPU. Verify WT ok and NM 0, dimensions, volume, and a preview before delivery.

- Set units upfront, batch a part or assembly into one or two eval calls, and use scene export for multi-part assemblies so no named part is dropped.

## Setup boundaries

- The skill is installed. The native binary and MCP server are not registered yet.

- Show the setup plan and get user approval before building with Cargo, downloading the npm package, registering an MCP server, or changing client configuration.

- Do not upload models or publish exports without explicit user approval.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Sculta on GitHub](https://github.com/wrong-nebula/sculta) for the upstream engine, skill, and setup docs.
