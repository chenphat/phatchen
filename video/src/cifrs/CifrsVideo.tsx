import { AbsoluteFill, Audio, Sequence, staticFile } from "remotion";
import { useKhmerFonts } from "../fonts";
import { Background } from "../Background";
import script from "./script.json";
import timeline from "./timeline.json";
import { SCENE_TYPES, Timer } from "./scenes";

type Clip = { file: string; speech: number; frames: number };
const tl = timeline as Record<string, Clip>;
const FPS = 30;

/* eslint-disable @typescript-eslint/no-explicit-any */
const scenes = (script.scenes as any[]).map((s) => {
  let acc = 0;
  const clips = s.clips.map((text: string, i: number) => {
    const c = tl[`${s.id}-${i}`];
    if (!c) throw new Error(`Missing audio for ${s.id}-${i}: run npm run tts:cifrs`);
    const from = acc;
    acc += c.frames;
    return { ...c, text, from };
  });
  const frames = Math.max(acc + (s.tail ?? 12), s.minFrames ?? 0);
  // Timer: seconds into the scene for a {clip, cue} reference. A cue is placed
  // proportionally to where its text sits inside the narration clip.
  const T: Timer = (x = {}) => {
    const c = clips[x.clip ?? 0];
    let off = 0;
    if (x.cue) {
      const i = c.text.indexOf(x.cue);
      if (i < 0) throw new Error(`${s.id}: cue "${x.cue}" not found`);
      off = (c.speech * i) / c.text.length;
    }
    return c.from / FPS + off + (x.delay ?? 0);
  };
  return { s, clips, frames, T };
});

export const CIFRS_FRAMES = scenes.reduce((a, x) => a + x.frames, 0);

export const CifrsVideo: React.FC = () => {
  useKhmerFonts();
  let from = 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#0A0E1F" }}>
      <Background label={script.label} />
      {scenes.map(({ s, clips, frames, T }) => {
        const start = from;
        from += frames;
        const Comp = SCENE_TYPES[s.type];
        return (
          <Sequence key={s.id} from={start} durationInFrames={frames} name={s.id}>
            <Comp s={s} T={T} />
            {clips.map((c: Clip & { from: number }, i: number) => (
              <Sequence key={i} from={c.from} durationInFrames={c.frames} name={`vo:${s.id}-${i}`} layout="none">
                <Audio src={staticFile(c.file)} />
              </Sequence>
            ))}
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
