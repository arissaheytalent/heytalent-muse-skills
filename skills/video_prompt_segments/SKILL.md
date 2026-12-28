# Video Prompt Segments

## Purpose

- Turn one video idea into a sequence of short, generatable prompt segments for tools such as Google Flow / Veo, keeping character, wardrobe, setting, and story continuous across cuts.

## Segment contract

Each segment states:

- Segment number and target duration in seconds.
- Start frame description and end frame description, so the next segment can inherit continuity.
- Subject with fixed descriptors reused verbatim in every segment.
- One dominant action and one camera move; no competing motions.
- Environment, lighting, and mood.
- Dialogue or audio exactly as spoken, or an explicit silent note.
- Negative constraints: artifacts, text, extra people, identity drift.
- Caption line for the segment when subtitles are planned.

## Workflow

1. Lock total duration, aspect ratio, platform, and the one idea the video must land.

2. Write the beat list first: hook, build, payoff. Curiosity may carry across segments, but every segment must still make sense alone.

3. Cut beats into segments that match the target tool's clip lengths; state the assumed clip length and verify it against current tool documentation before generation.

4. Repeat continuity anchors word for word. Change only what the story changes.

5. Mark which segments need a reference image, start frame, or end frame, and where each frame comes from.

6. Hand segments to google_flow_video_production for generation planning, whisperx_subtitles for captions, and remotion or hyperframes for assembly and overlays.

## Rules

- Do not copy another creator's script, footage, or claims. Adapt structure only, with Arissa's own angle and proof.

- Label realistic AI people and scenes. No real-person imitation without consent.

- Keep prompts speakable and specific; cut adjectives that do not change the frame.

- State what is planned versus generated. Never claim a segment was rendered when only the prompt exists.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
