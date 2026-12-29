# Social Publishing Package Check

## Build the package checklist first

- Read the standing package specification in memory and the current brief before drafting, rendering, or uploading. Treat every element in that specification as part of the deliverable, not as an optional extra to add after publishing.

- Confirm whose account, niche, and audience the post serves before researching or drafting. Keep another creator's theme, account, or audience out of the work unless the user asks to borrow that mechanism.

- List the checklist for this post before production. Cover each destination, each language and audience, the caption format, on-screen text style and size, the opening frame, the audio mix, disclosure placement, watermark, cover or thumbnail, companion story, and preview file size when the specification names them.

- Give every image asset its own row naming the surface it lives on, its orientation, its dimensions, and where text may sit. A photo post cover, a video thumbnail, a story, and a landscape profile banner are four different assets even when they share one subject and one sitting, and a specification written for one does not transfer to another. When the user corrects which surface an asset is for, stop work on the old specification and restate the new surface and orientation before generating again, so the correction lands before the next credit or render rather than after it.

- Write the publish order and the gap between destinations into the checklist whenever the brief staggers them, such as one platform first and the next hours later. A package ready for every destination is not permission to publish them all at once, and a crossposting route still needs its own slot in that order.

- Lock execution for every slot, not only the order, well before the first slot arrives. Name who uploads each destination, whether that account can use native scheduling or must publish live at the slot, whether an approval card will be needed at that moment, and whether schedule capacity is actually free once recurring watchers are counted. A ready package with no named executor and no reserved capacity is not scheduled, however complete the media is. When the executor question goes unanswered, escalate it with a decision deadline hours ahead of the slot rather than minutes, and keep a manual upload fallback with a reminder ready so silence does not quietly become a missed slot.

## Assemble every piece before approval

- Prepare the final media for each destination, the full caption in every required language, the cover or thumbnail, and the companion story asset as one package. Ask for approval on the complete package, and name any missing piece as not ready instead of publishing a partial version and patching it later.

- Audit the caption against a written element list before showing it. Name the required elements, such as the greeting, the motivation, and the call to action, and the forbidden ones, such as an explicit boast or a generic line another creator could post unchanged, then check the draft element by element. Every revision keeps all required elements and drops none while fixing the one the user flagged, because fixing tone while losing the greeting just trades one correction for the next.

- Put required attribution where it travels with the post. Credit licensed data, assets, and music in the caption body and in a safe zone end frame, and treat the first comment as a supplement for licence links rather than the only home for credit, because comments sink and do not always travel when a post is shared. Check caption claims in the same pass, so a place outside the city is not written as part of a route inside it and distinct cultures shown in sequence are separated in words rather than left to read as one.

- Name the identity source of any person in the media before approval. Confirm the image came from that person's approved character reference or real photo, and hold the post when it was generated from a description alone, since a face the user does not recognise forces a delete and repost that some destinations cannot undo cleanly.

- Set the cover at upload time. Check the connector doc first for whether a cover can be changed after publishing, and when it cannot, hold the upload until the approved cover is ready.

- Hold the approved cover for about a second at the tail of the video when a destination picks its thumbnail from video frames, so that frame can be selected as the thumbnail after upload. Keep the separate cover file as well, and check the title at phone width so the key name sits early and nothing important is cut off.

- Inspect the cover face before sending it for approval. Pick a frame with eyes open and a pleasant expression, check the face survives the grid crop, and confirm no hook text or call to action chip hides behind the photo. Choose another frame rather than sending a closed eye cover for the user to catch.

- Inspect the opening frames at phone size before approval. Confirm the intended subject is clearly visible at the start and that required on-screen text is large and legible in its specified style, rather than shrinking a second language into small subtitles.

- Place disclosure where the platform rules and the standing specification require it, and do not repeat a visual disclosure label across frames unless a platform rule requires that repetition.

- Balance the audio mix before approval whenever music or effects sit under speech in the file. Measure the voice and the music separately, duck the music well below the voice, and report the measured levels without claiming to hear the result like a human ear. Name the seconds the user should ear check so every spoken word stays clear without effort.

- Send a small preview file first when the user has a slow connection or asks for one, and label it as the preview. Send or upload the full-quality version only after the preview is approved.

## Publish and verify the whole package

- Run a brand audit on the exact file for each destination before uploading it. Read the watermark and handle burned into the frames and compare them with the account name that destination publishes under, and stop the upload on any mismatch, because another account's handle in the video reads as a reupload and forces a delete and repost.

- Recheck the latest instruction and the live status immediately before each destination upload. A hold or correction can arrive while an earlier destination is processing, so never announce that a hold is locked until you have verified that destination is not already live, and report honestly when one went out before the hold arrived.

- Publish each destination from the approved package at its place in the written order and gap, and verify each one separately after processing. Check the live caption, cover, opening frame, companion story, and voice over music balance on every destination, not only that the upload was accepted. A platform added track needs the same measured check and user ear check as a mixed in one, because its level is chosen after upload.

- Treat an approval blocked or interrupted publish as unknown until checked. When a slot passes waiting on an approval card, tell the user at once that the slot is slipping and what tap unblocks it, rather than reporting the schedule as intact. When a publish is cut by a restart or a dropped session, check the account's live posts for a duplicate before publishing again, then report the real live time against the planned slot.

- Prove an auto crossposting route on its first real slot instead of assuming it fired. Confirm the crossed post exists on the receiving account, remember that comments and pinned information usually do not cross with it, and keep a manual fallback ready for that first slot.

- Report each destination and each package element as live, failed, or still missing. Name the exact element that needs a user action in the app when a connector cannot change it after publishing.

## Get the account route right before claiming a limit

- Name which of three separate routes a task needs before starting it. A linked connector manages accounts already connected and can post and read there, a browser session signs in or signs up on the site itself and reaches profile fields the connector lacks, and the user's phone app session is a third route again. A post going out through the connector proves nothing about the browser being signed in.

- Check the connector doc and the browser signup route before saying a new account, page, or channel cannot be created from here. Creating a channel or page inside an account that is already signed in is a different job from signing up a brand new account, and only the second needs a new password set through the secure entry flow.

- Never guess how another person created their accounts. Ask them or check the record, and keep what is proven separate from what is assumed when reporting the route back.

- Treat a browser login rejection as a rejection of that browser attempt, not as proof the password is wrong, especially when the same login works on the user's phone. Stop retrying after repeated rejections so the account does not lock, tell the user to keep the working phone session signed in, and offer the phone route for the profile work instead of looping the same login.

- Never ask for a password or a one time code in chat. Use the secure entry card for passwords and the protected code flow for sign in codes, and say which route is waiting on what.

## Available connectors

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for publishing and verifying Facebook posts, reels, covers, and stories where supported.

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for publishing and verifying Instagram posts, reels, covers, and stories where supported.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Show the checklist with the draft so the user can spot a missing language, cover, or story before any upload starts.

- Reuse an approved package template for repeat posts, then recheck every element against the new brief instead of assuming the last package still fits.
