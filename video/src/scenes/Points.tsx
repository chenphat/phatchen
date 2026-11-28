import { useVideoConfig } from "remotion";
import content from "../content.json";
import timeline from "../timeline.json";
import { useGsap } from "../useGsap";
import { Stage } from "../Stage";
import { C, F } from "../theme";

const tl0 = timeline as Record<string, { frames: number }>;

export const pointStarts = (() => {
  let acc = 0;
  return content.points.map((_, i) => {
    const s = acc;
    acc += tl0[`point${i + 1}`].frames;
    return s;
  });
})();

const Tag: React.FC<{ color: string; label: string }> = ({ color, label }) => (
  <span style={{
    flexShrink: 0, fontFamily: F.body, fontWeight: 800, fontSize: 36, color: C.bg, background: color,
    borderRadius: 14, padding: "0 18px 4px", lineHeight: 1.7, marginRight: 22,
  }}>{label}</span>
);

export const Points: React.FC = () => {
  const { fps } = useVideoConfig();
  const scope = useGsap((tl) => {
    tl.from(".heading", { y: -80, opacity: 0, duration: 0.5, ease: "power3.out" }, 0);
    pointStarts.forEach((start, i) => {
      const t = start / fps;
      const card = `.card${i}`;
      tl.from(card, { x: i % 2 ? 900 : -900, rotate: i % 2 ? 6 : -6, opacity: 0, duration: 0.65, ease: "power4.out" }, t + 0.1)
        .from(`${card} .num`, { scale: 0, duration: 0.45, ease: "back.out(3)" }, t + 0.45)
        .from(`${card} .row`, { y: 30, opacity: 0, stagger: 0.9, duration: 0.4, ease: "power2.out" }, t + 1.1)
        .to(card, { borderColor: C.yellow, boxShadow: "0 0 50px rgba(255,210,63,0.25)", duration: 0.3 }, t + 0.2);
      if (i > 0) {
        tl.to(`.card${i - 1}`, { borderColor: C.line, boxShadow: "0 0 0 rgba(0,0,0,0)", opacity: 0.55, scale: 0.97, duration: 0.4 }, t);
      }
    });
  });

  return (
    <Stage ref={scope} style={{ padding: "110px 44px 180px", alignItems: "center", justifyContent: "center" }}>
      <div className="heading" style={{
        fontFamily: F.title, fontSize: 80, color: C.yellow, lineHeight: 1.8, marginBottom: 24,
      }}>{content.pointsHeading}</div>
      <div style={{ display: "flex", flexDirection: "column", gap: 40, width: "100%" }}>
        {content.points.map((p, i) => (
          <div key={i} className={`card${i}`} style={{
            background: C.card, border: `4px solid ${C.line}`, borderRadius: 40,
            padding: "32px 38px 40px", backdropFilter: "blur(8px)",
          }}>
            <div style={{ display: "flex", alignItems: "center", gap: 24, marginBottom: 10 }}>
              <div className="num" style={{
                width: 100, height: 100, borderRadius: 26, background: C.yellow, color: C.bg,
                fontFamily: F.body, fontWeight: 800, fontSize: 60, display: "flex",
                alignItems: "center", justifyContent: "center", lineHeight: 1,
              }}>{p.num}</div>
              <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: 70, color: C.text, lineHeight: 1.6 }}>
                {p.title}
              </div>
            </div>
            <div className="row" style={{ display: "flex", alignItems: "flex-start", marginTop: 8 }}>
              <Tag color={C.fin} label="ហិរញ្ញវត្ថុ" />
              <span style={{ fontFamily: F.body, fontWeight: 600, fontSize: 46, color: C.text, lineHeight: 1.6, whiteSpace: "nowrap" }}>{p.a}</span>
            </div>
            <div className="row" style={{ display: "flex", alignItems: "flex-start", marginTop: 12 }}>
              <Tag color={C.cost} label="ថ្លៃដើម" />
              <span style={{ fontFamily: F.body, fontWeight: 600, fontSize: 46, color: C.text, lineHeight: 1.6, whiteSpace: "nowrap" }}>{p.b}</span>
            </div>
          </div>
        ))}
      </div>
    </Stage>
  );
};
