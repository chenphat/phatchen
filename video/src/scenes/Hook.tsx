import content from "../content.json";
import { useGsap } from "../useGsap";
import { Stage } from "../Stage";
import { C, F } from "../theme";

const h = content.hook;

export const Hook: React.FC = () => {
  const scope = useGsap((tl) => {
    tl.from(".q", { scale: 0, rotate: -12, duration: 0.5, ease: "back.out(2.2)" }, 0)
      .from(".ta", { x: -1100, duration: 0.6, ease: "power4.out" }, 0.35)
      .from(".vs", { scale: 0, rotate: 180, duration: 0.5, ease: "back.out(2.5)" }, 0.85)
      .from(".tb", { x: 1100, duration: 0.6, ease: "power4.out" }, 1.1)
      .to(".vs", { scale: 1.15, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }, 1.8)
      .to(".ta", { textShadow: `0 0 40px ${C.fin}`, duration: 0.4 }, 2.0)
      .to(".tb", { textShadow: `0 0 40px ${C.cost}`, duration: 0.4 }, 2.2)
      .to(".q", { y: -10, duration: 0.6, yoyo: true, repeat: 3, ease: "sine.inOut" }, 1.2);
  });

  const title: React.CSSProperties = {
    fontFamily: F.title, fontSize: 84, lineHeight: 1.75, textAlign: "center", whiteSpace: "nowrap",
  };

  return (
    <Stage ref={scope} style={{ alignItems: "center", justifyContent: "center", gap: 10 }}>
      <div className="q" style={{
        fontFamily: F.body, fontWeight: 800, fontSize: 76, color: C.bg, background: C.yellow,
        padding: "6px 48px 14px", borderRadius: 28, marginBottom: 50, lineHeight: 1.6,
        boxShadow: `0 20px 60px rgba(255,210,63,0.35)`,
      }}>
        {h.question}
      </div>
      <div className="ta" style={{ ...title, color: C.fin }}>{h.titleA}</div>
      <div className="vs" style={{
        fontFamily: F.body, fontWeight: 800, fontSize: 52, color: C.text, width: 200, height: 200,
        borderRadius: "50%", display: "flex", alignItems: "center", justifyContent: "center",
        background: `linear-gradient(135deg, ${C.fin}, ${C.cost})`, margin: "10px 0", lineHeight: 1.6,
        boxShadow: "0 0 0 10px rgba(255,255,255,0.12)",
      }}>
        {h.vs}
      </div>
      <div className="tb" style={{ ...title, color: C.cost }}>{h.titleB}</div>
    </Stage>
  );
};
