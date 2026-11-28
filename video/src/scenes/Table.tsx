import { useVideoConfig } from "remotion";
import content from "../content.json";
import timeline from "../timeline.json";
import { useGsap } from "../useGsap";
import { Stage } from "../Stage";
import { C, F } from "../theme";

const t = content.table;
const tlj = timeline as Record<string, { frames: number }>;

const rowStarts = (() => {
  let acc = tlj.tableIntro.frames;
  return t.rows.map((_, i) => {
    const s = acc;
    acc += tlj[`row${i + 1}`].frames;
    return s;
  });
})();

const cell: React.CSSProperties = {
  fontFamily: "'Noto Sans Khmer', sans-serif", fontWeight: 700, fontSize: 52, lineHeight: 1.55,
  padding: "40px 14px 46px", display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center",
};
const grid: React.CSSProperties = { display: "grid", gridTemplateColumns: "0.95fr 1fr 1fr", gap: 12 };

export const Table: React.FC = () => {
  const { fps } = useVideoConfig();
  const scope = useGsap((tl) => {
    tl.from(".heading", { scale: 0.6, opacity: 0, duration: 0.5, ease: "back.out(2)" }, 0)
      .from(".head > div", { y: -40, opacity: 0, stagger: 0.12, duration: 0.4, ease: "power3.out" }, 0.3);
    rowStarts.forEach((s, i) => {
      const at = s / fps;
      tl.from(`.r${i}`, { x: -120, opacity: 0, duration: 0.45, ease: "power3.out" }, at)
        .from(`.r${i} .hl`, { scale: 0.5, duration: 0.4, ease: "back.out(3)" }, at + 0.15)
        .to(`.r${i}`, { backgroundColor: "rgba(255,210,63,0.16)", duration: 0.25 }, at)
        .to(`.r${i}`, { backgroundColor: "rgba(255,255,255,0.05)", duration: 0.5 }, at + 1.6);
    });
  });

  return (
    <Stage ref={scope} style={{ padding: "110px 36px 200px", alignItems: "center", justifyContent: "center" }}>
      <div className="heading" style={{ fontFamily: F.title, fontSize: 84, color: C.yellow, lineHeight: 1.8, marginBottom: 44 }}>
        {t.heading}
      </div>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", gap: 18 }}>
        <div className="head" style={grid}>
          <div style={{ ...cell, color: C.muted, fontSize: 40 }}>លក្ខណៈ</div>
          <div style={{ ...cell, background: C.fin, color: C.bg, borderRadius: 24 }}>{t.colA}</div>
          <div style={{ ...cell, background: C.cost, color: C.bg, borderRadius: 24 }}>{t.colB}</div>
        </div>
        {t.rows.map((r, i) => (
          <div key={i} className={`r${i}`} style={{ ...grid, background: "rgba(255,255,255,0.05)", borderRadius: 24, border: `2px solid ${C.line}` }}>
            <div style={{ ...cell, color: C.yellow, justifyContent: "flex-start", fontSize: 46, paddingLeft: 26 }}>{r.label}</div>
            <div className="hl" style={{ ...cell, color: C.fin }}>{r.a}</div>
            <div className="hl" style={{ ...cell, color: C.cost }}>{r.b}</div>
          </div>
        ))}
      </div>
    </Stage>
  );
};
