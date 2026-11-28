import content from "../content.json";
import { useGsap } from "../useGsap";
import { Stage } from "../Stage";
import { C, F } from "../theme";

const o = content.outro;

export const Outro: React.FC = () => {
  const scope = useGsap((tl) => {
    tl.from(".l1", { y: 80, opacity: 0, duration: 0.5, ease: "power3.out" }, 0)
      .from(".cta", { scale: 0, duration: 0.6, ease: "elastic.out(1, 0.5)" }, 0.5)
      .from(".sub", { opacity: 0, y: 30, duration: 0.5 }, 1.1)
      .from(".hand", { x: 300, y: 300, opacity: 0, duration: 0.6, ease: "power3.out" }, 1.4)
      .to(".hand", { scale: 0.85, duration: 0.15, yoyo: true, repeat: 1 }, 2.05)
      .fromTo(".ripple", { scale: 0.4, opacity: 0.9 }, { scale: 2.4, opacity: 0, duration: 0.8, ease: "power2.out" }, 2.1)
      .to(".cta", { scale: 1.08, duration: 0.15, yoyo: true, repeat: 1 }, 2.1)
      .to(".cta", { boxShadow: "0 0 90px rgba(255,92,138,0.8)", duration: 0.5, yoyo: true, repeat: 5, ease: "sine.inOut" }, 2.4);
  });

  return (
    <Stage ref={scope} style={{ alignItems: "center", justifyContent: "center" }}>
      <div className="l1" style={{ fontFamily: F.title, fontSize: 100, color: C.text, lineHeight: 1.8, marginBottom: 60 }}>
        {o.line1}
      </div>
      <div style={{ position: "relative" }}>
        <div className="ripple" style={{
          position: "absolute", left: "50%", top: "50%", width: 260, height: 260, marginLeft: -130, marginTop: -130,
          borderRadius: "50%", border: `8px solid ${C.yellow}`, opacity: 0,
        }} />
        <div className="cta" style={{
          fontFamily: F.body, fontWeight: 800, fontSize: 78, color: C.text, lineHeight: 1.6,
          background: `linear-gradient(135deg, ${C.cost}, #FF8A3D)`, padding: "18px 70px 28px", borderRadius: 999,
          boxShadow: "0 20px 60px rgba(255,92,138,0.45)",
        }}>
          {o.cta}
        </div>
        <svg className="hand" width="130" height="150" viewBox="0 0 26 30" style={{ position: "absolute", right: -30, bottom: -130 }}>
          <path d="M3 2 L3 24 L9 18.5 L13 28 L17 26.3 L13 17 L21 17 Z" fill="#FFFFFF" stroke={C.bg} strokeWidth="1.6" strokeLinejoin="round" />
        </svg>
      </div>
      <div className="sub" style={{ fontFamily: F.body, fontWeight: 600, fontSize: 52, color: C.muted, marginTop: 200, lineHeight: 1.6, textAlign: "center", padding: "0 60px" }}>
        {o.sub}
      </div>
    </Stage>
  );
};
