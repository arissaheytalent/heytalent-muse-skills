# Google Flow Video Production

## Scope

- This is a planning and prompt workflow skill for Google Flow (Veo text-to-video and image-to-video, Imagen / Nano Banana frames).

- Do not log in, sign up, store credentials, spend credits, or generate media unless Arissa explicitly asks for that exact generation and approves the prompt, aspect ratio, duration, and credit cost first.

- Never automate a signed-in Flow session or bypass platform limits, watermarks, or content policies.

## Workflow

1. Lock the brief: goal, audience, aspect ratio (9:16 for Reels unless told otherwise), total duration, dialogue or silent, captions, and credit ceiling.

2. Break the video into short generatable segments. Use the video_prompt_segments skill so each segment carries one clear action, camera move, and continuity anchors.

3. Define continuity before prompting: character appearance, wardrobe, setting, lighting, props, and reference frames. Reuse the same descriptors verbatim across segments.

4. Write each prompt with subject, action, environment, camera, lighting, mood, audio or dialogue, and negative constraints. Keep one dominant motion per segment.

5. Plan start and end frames for image-to-video when continuity matters; note which frame each segment inherits.

6. QA plan before generation: identity drift, hands and faces, text artifacts, lip-sync, audio drift, aspect and safe areas, and AI labeling.

7. Assemble approved clips with ffmpeg or the remotion / hyperframes skills; add captions with whisperx_subtitles when speech needs subtitles.

## Honesty rules

- State clearly what was only planned versus actually generated. Do not claim a clip exists, a model supports a feature, or a price applies without checking current Flow documentation or the live account.

- Label realistic AI people and scenes as AI in the final post. Do not imitate a real person without their consent.

- Keep Arissa's face, voice, experience, and final approval in the loop; AI assists, it does not replace her judgment.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
