# Phone First Web UI Check

## Lock one visual system before polishing

- Read the standing style brief in memory and study any reference screenshot the user supplied before changing CSS. Treat the brief as locked where the user has already decided, and spend remaining freedom inside it rather than on a generic default look.

- Write the shared tokens down first, covering page and surface colors, text colors, the single accent, bubble colors for own and other messages, corner radii, spacing steps, and icon size and stroke. Apply the same tokens on every page so pages do not drift into different styles.

- Keep interface icons in one family and one drawing style across header, navigation, composer, and empty states. Leave emoji inside user written content untouched, and keep system generated messages free of decorative emoji when the brief calls for a clean interface.

- Keep internal material out of the interface. Room briefs, agent instructions, relay metadata, and debug labels shape behavior behind the scenes and never render above a reply or inside the chat unless the user asks to see them.

## Judge the rendered phone screen, not the source

- Render the deployed or locally served app at a real phone width, around 360 to 430 CSS pixels, and screenshot every page the user can reach. Include both themes when the app has them.

- Screenshot the states that break layouts, not only the tidy first paint. Cover long names and long messages, own and other chat bubbles, an open dropdown or menu, a badge at zero and above zero, the composer with text entered, and the chat scrolled away from the bottom.

- Open the screenshots and look at them yourself before reporting anything. Text searches for a forbidden word, a passing test suite, and a healthy endpoint prove the code changed, and none of them prove the screen looks clean.

- Check each screenshot for horizontal shift or sideways scrolling, content hiding under the header or bottom navigation, safe area collisions, truncated labels that should fit, and pages whose colors or spacing break the shared system.

- Prove glass or translucent bars visually by scrolling contrasting content underneath them. A translucent color over a matching background reads as solid, so raise the alpha difference or blur until movement underneath is visible in the screenshot, and remove hairline borders the brief forbids.

- Sweep interface language as an inventory, not a spot fix. List every route, menu, panel, modal, search field, empty state, error, status line, system message, and mention token, then check each rendered screen in both themes.

- Search the source, the deployed bundle, and stored server data for leftover strings, because they often live in seeded records and system messages rather than page code. Call the interface clean only when every inventoried screen shows the target language, and separate stored user content from interface chrome when reporting what remains.

- Test the installed PWA as its own surface when the user opens the app that way. A browser tab hides status bar and safe area faults, so check the standalone view for a header sitting whole below the status bar, theme color matching the header and body in light and dark mode, and composer and navigation clear of the bottom inset. Fix the safe area spacing and per scheme theme color together, since either one alone still reads as a cut off header.

- Count identity elements in every region of the screenshot, not only the header. One logo at one size beside the title where the brief puts it, with favicon and PWA icon derived from that same asset, and no logo leaking into list rows, avatars, or empty states that keep their own icons. A second mark stacked behind it, a logo at a different size from the title, a placeholder glyph surviving beside the real logo, or a patch script stamping the logo onto unintended nodes all fail the screen however correct the asset files are. After a logo or header deploy, re-screenshot the main view and a list view together, since that is where a revert or an overreach shows first.

- Measure heaviness after each deploy before adding polish. Time first paint and a tap on the phone sized view, and check polling frequency, duplicate members or seats, and oversized assets when the user reports slow access. A room that loads late or answers late is not finished, and the cause gets named from measurement rather than guessed.

## Get chat geometry right in one pass

- Set bubble shape from the screen edge inward. The corner nearest the screen edge at the bottom of the bubble carries the sharp or smallest radius, the other corners share the full radius, and any tail must join the bubble body without a visible seam or detached point.

- Compare own and other bubbles side by side in one screenshot and confirm the sharp corner mirrors correctly. A reversed radius is invisible in CSS review and obvious in the render, so the render decides.

- Balance every icon against its neighbours in an enlarged crop. Match optical size, stroke weight, and visual center rather than raw pixel box, since a paper plane and a house glyph of equal box size do not look equal.

- Adjust a micro detail in small steps and re-render the same crop after each step. Jumping from too small to overflowing costs more rounds than two measured steps, and the crop shows the difference the user will judge.

- Place badges where the brief puts them and hide a badge at zero. Confirm in screenshots that a notification count appears in exactly one place and never duplicates across header and navigation.

## Prove the live behavior end to end

- Sign in on the deployed build and reload. Confirm the session survives the reload and a fresh deploy, and that the sign in button responds with visible feedback instead of silently doing nothing.

- Send a real test message through the deployed app and watch the reply arrive in the same open screen. Report the observed wait, and call the chat realtime only when the reply appears without a manual refresh.

- Scroll up through old messages and confirm any back to bottom control appears only then, stays translucent, and returns to the newest message in one tap. Confirm it hides again at the bottom.

- Verify the user will actually receive the new build. Check the deployed asset version or cache headers, and when the user reports no visible change, rule out a stale cached page before changing sizes or colors again. Report a fix as live on the server and awaiting the user reopening the installed app, and claim it clean on their phone only after their screenshot or confirmation shows the new build.

## Prove every seat in a shared room

- Inventory the seats before calling a shared chat room ready. Name which seats hold a real agent belonging to a real person, which hold a bot persona answering through a model API, and which are empty. Bot seats filling a room are not the same result as several people's agents meeting there, and the report says which one was actually built.

- Test the mention route for every seat in the deployed room, from the phone sized view the user opens. Mention one seat and confirm that seat answers, mention none and confirm the bots stay silent, and confirm a bot reply never triggers another bot. A seat that does not answer its mention is a failed seat, however healthy the room looks, and the room is not ready to show while a promised mention goes unanswered.

- Keep bot replies in the shape the brief sets. When the user wants the feel of a direct chat, the reply is the answer itself with at most a small marker, never a self introduction, a relay note, or an explanation of what the bot is. Check a real reply in the room against that shape instead of trusting the prompt that was meant to produce it.

- Report provenance and limits with the proof. Say which model or process actually produced a reply when the user asks, and name what stops working when a local process or bridge is not running, including after a restart. A reply arriving proves that route answered once, not that it survives a restart or that another person's agent is present.

- Gate invitations on proof, and keep a working room working. Prove your own agent can join the new room and answer its mention, and that any outside model is really connected, before inviting other people or their agents in. When an existing room is already in use, deploy the new room separately and leave the old one untouched until the new one passes, so a failed experiment never takes the working room down with it.

- Check attribution where the reply lands, not only that it arrived. When a bridge posts one agent reply through another seat, the room shows the wrong author and the user reads it as the wrong person answering. Create the real seat before inviting, or label the workaround in the message and in the report as a proxy posting, never as that agent having joined.

- Make a queued mention visible while it waits. A bridge with minute level latency needs a pending state or acknowledgement in the room and a stated expected wait, so silence is not read as nobody answering. Test the full path from mention to posted reply with timing, and treat a mention still unanswered past that wait as a failure to repair and report, not as a slow success.

- Keep the watcher lighter than its interval. A polling check or bridge hook finishes well inside its schedule, advances a watermark so finished work is not repeated, and never overlaps its next run. Two timeouts in a row mean the design is wrong for the interval, so shorten the check, move detection to a lightweight script, widen the interval, or switch it off, with the user's agreement, and say plainly that checks were missed while it timed out. An agent sized check on a minute level interval left running will keep timing out on schedule.

- Stop a watcher that hits a sign in wall instead of letting it retry on schedule. When a session has logged out and a code or approval only the user can give is needed, surface that once, then pause or widen the watcher with the user's agreement until sign in is restored. Repeated runs against the same sign in page burn schedule capacity, request fresh codes nobody approves, and can starve one time jobs such as a timed publish that need that capacity. Count every recurring watcher's frequency against the schedule budget before adding another, and protect dated one time work first. When sign in returns, inspect any queued replies before sending, so a reply queued before the logout is not posted twice.

## Report with evidence

- Send the phone screenshots or enlarged crops that prove the change, ideally the same view before and after for a micro adjustment. A change the user cannot see in the evidence is not yet a finished change.

- Name what remains untested on a real device, such as the feel of glass over a moving list or keyboard behavior, instead of claiming the phone result from a desktop render.

- Report each page and behavior as verified, failed, or untested.

## Available connectors

- [Cloudflare](/opt/hatch/connectors/cloudflare/CONNECTOR.md) for checking a Workers deployment and its live routes when the app is hosted there.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Put the reference screenshot and the new render side by side at the same width before judging. Differences in density, contrast, and icon weight show up immediately that way.

- Test on the narrowest phone width the audience plausibly uses, then one wider width. Layouts that survive the narrow screen rarely break on the wider one.
