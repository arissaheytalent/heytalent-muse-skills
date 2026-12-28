# Free GPU Model Test

## Budget the quota before the first run

- State the free tier limits in plain words before starting. The GPU is borrowed under a per account quota, the session is ephemeral, and installed packages and downloaded weights do not persist as a ready tool. Storage that survives is separate from compute that does not.

- Sequence the day's tests by value before spending quota. A failed or oversized experiment burns the same quota as the test the user actually needs, so run the highest value, smallest test first and name what will no longer fit if it runs long.

- Treat another person still generating as their account quota, not evidence about this account. Report whose quota is exhausted, what consumed it, and that recovery timing is the provider estimate rather than a promise.

- Ask for a proven recipe before trial and error when someone has already run the same model. Exact variant, resolution, frames, steps, guidance, loading order, offload or quantization, generation time, and quality limits save more quota than any clever guess.

## Prove hardware fit on paper first

- Check the model requirements against the actual GPU before downloading weights. Cover VRAM, system RAM, GPU generation or compute capability, and resolution the requirement assumes. A model needing a newer GPU generation fails on an older card however much VRAM it has, and that check costs no quota.

- Read the code licence and the weights licence separately. Open code beside restricted weights is common, and the weights terms decide commercial use, region, and revenue conditions.

- Plan the loading order for tight memory before the first load. Encode prompts and free the text encoder before loading the transformer when the recipe calls for it, and choose quantization or offload from the proven recipe rather than after an out of memory failure has spent the session.

## Run the smallest test that proves the claim

- Generate the shortest, smallest output that still answers the question, such as a few seconds of video or one short audio clip. Scale up only after the small test passes, and say what the small test does not prove about longer or larger output.

- Label reference material and generated results so they cannot be confused. A reference voice or source photo sent beside the result reads as the result when it sounds or looks close, so name each file for what it is and state which one the model produced.

- Judge quality on the output the user will actually use. Face stability, hand motion, lip movement, and voice likeness get named from the generated file, with the user ear or eye as the final judge where the tool cannot hear or see like a person.

- Save outputs and the recipe out of the session before it ends. Download the result file and record the exact settings while the session is alive, since the next session starts from installation again.

## Report what the test proved

- Report the recipe with the result. Model variant, hardware, resolution, frames and frame rate or audio length, steps and guidance, loading method, generation time, and quota consumed let the next run repeat the success instead of rediscovering it.

- Separate proven, failed, and untested. A model that ran once at small size is not a daily production route, a hardware rejection is not a model quality judgement, and an untested larger variant stays untested until quota and hardware allow it.

- Name the next test and what it waits on, such as quota recovery or a proven recipe from a collaborator, so a paused test is not read as a finished one.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Google Colab](https://colab.research.google.com/) for free GPU notebook sessions. Carry the notebook, reference files, and the exact recipe into the browser task, and verify the assigned GPU type before running heavy cells.

## Alternatives for better results

- Reuse generated assets such as speaking masters and cloned voice references across episodes when the brief allows it, so scarce quota buys new capability rather than repeats.

- Compare a hosted generation route on cost and realism before committing production to a free notebook. Free compute with a hard quota can cost more in waiting than a paid credit for the shots that must look real.
