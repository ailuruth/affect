# How to make her video for FATE (D173, D174)

Short enough to follow while filming. Why each point matters is in brackets.

## Settings
- **One continuous take, 30–60 s** (at least 20 s). No cuts, transitions or edits. [The tracker follows one sequence; the run keeps the longest unbroken stretch that stays her.]
- **25 or 30 fps, constant frame rate; 1080p (at least 720p); MP4 (H.264).** Audio is not used.
- **Camera fixed** (tripod, or a static camera in the generator): no zoom, pan, stabilisation crop or portrait-mode blur. [The tracker fixes its crop box from the first frame.]
- **Exposure, white balance and focus locked.** No beauty filter. [Changing colour or sharpness reads as a changing face.]

## Framing and light
- **Whole head, hair and shoulders in frame, with margin:** her face takes about a third of the frame's height, and her head stays inside the frame at full turns. [The crop is 2.5 times the face box.]
- **She stays in place:** turning, not walking or leaning out of frame.
- **Plain background that contrasts with her blonde hair** (mid-grey or darker), no pattern. [Matting separates hair from background.]
- **Soft, even, frontal light;** no backlight, hard shadows, flicker or coloured light.
- **Nothing over the face:** no hands, no glasses, no hair across the eyes, no other person.

## What she does, in order
1. **0–3 s: frontal, neutral, still, eyes open.** [The first frame sets the crop; MICA takes her identity from the most frontal frame.]
2. **Slow head turns, about 3–4 s each way, back to front between them:**
   - left to a full profile and back, then right to a full profile and back [her profile is why this video exists];
   - up about 30° and back, then down about 30° and back.
3. **Talking,** about 15 s of natural speech, with the head mostly frontal and moving a little.
4. **Expressions,** each held about a second:
   - a small smile, then a full smile;
   - laughing;
   - mouth wide open ("ah");
   - eyebrows raised, then a frown;
   - several natural blinks, eyes wide, eyes squinting.
5. **End:** a frontal neutral hold of 2 s.

## If the generator only makes short clips
Make each clip start from the same frontal neutral frame (REF's front view), with the same framing and light, and send them separately, not joined. Tell me; the run then tracks them as one subject. [A hard cut inside one file breaks tracking.]

## Then
Put the file in ~/Downloads (e.g. her_video.mp4) and say so.
1. **On the Mac:** I run the frame filter (D173) and report the kept spans and yaws.
2. **I then pack the GPU job** (training/face_fate).
3. **You start it;** I do not start paid GPU work.
