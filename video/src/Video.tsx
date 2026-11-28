import "@fontsource/moul/400.css";
import "@fontsource/noto-sans-khmer/600.css";
import "@fontsource/noto-sans-khmer/700.css";
import "@fontsource/noto-sans-khmer/800.css";
import { useEffect, useState } from "react";
import { AbsoluteFill, Audio, Sequence, continueRender, delayRender, staticFile } from "remotion";
import content from "./content.json";
import timeline from "./timeline.json";
import { Background } from "./Background";
import { Hook } from "./scenes/Hook";
import { Points } from "./scenes/Points";
import { Table } from "./scenes/Table";
import { Outro } from "./scenes/Outro";

type Clip = { file: string; frames: number };
const tl = timeline as Record<string, Clip>;
const sum = (ids: string[]) => ids.reduce((a, id) => a + tl[id].frames, 0);

const pointIds = content.points.map((_, i) => `point${i + 1}`);
const tableIds = ["tableIntro", ...content.table.rows.map((_, i) => `row${i + 1}`)];

export const SCENES = [
  { id: "hook", el: <Hook />, clips: ["hook"] },
  { id: "points", el: <Points />, clips: pointIds },
  { id: "table", el: <Table />, clips: tableIds, tail: 20 },
  { id: "outro", el: <Outro />, clips: ["outro"], tail: 30 },
].map((s) => ({ ...s, frames: sum(s.clips) + (s.tail ?? 0) }));

export const TOTAL_FRAMES = SCENES.reduce((a, s) => a + s.frames, 0);

/** Wait for Khmer webfonts before any frame is captured. */
const useFonts = () => {
  const [handle] = useState(() => delayRender("Loading Khmer fonts"));
  useEffect(() => {
    Promise.all([
      document.fonts.load("104px Moul", "គណនេយ្យ"),
      document.fonts.load("800 40px 'Noto Sans Khmer'", "គណនេយ្យ"),
      document.fonts.load("700 40px 'Noto Sans Khmer'", "គណនេយ្យ"),
      document.fonts.load("600 40px 'Noto Sans Khmer'", "គណនេយ្យ"),
    ]).then(() => document.fonts.ready).then(() => continueRender(handle));
  }, [handle]);
};

export const Video: React.FC = () => {
  useFonts();
  let from = 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#0A0E1F" }}>
      <Background />
      {SCENES.map((s) => {
        const start = from;
        from += s.frames;
        let clipFrom = start;
        return (
          <Sequence key={s.id} from={start} durationInFrames={s.frames} name={s.id}>
            {s.el}
            {s.clips.map((id) => {
              const at = clipFrom - start;
              clipFrom += tl[id].frames;
              return (
                <Sequence key={id} from={at} durationInFrames={tl[id].frames} name={`vo:${id}`} layout="none">
                  <Audio src={staticFile(tl[id].file)} />
                </Sequence>
              );
            })}
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
