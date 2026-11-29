import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { C, F } from "./theme";

export const Background: React.FC<{ label?: string }> = ({ label = "មេរៀនគណនេយ្យខ្លី" }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = frame / 30;
  const progress = interpolate(frame, [0, durationInFrames - 1], [0, 100]);
  return (
    <AbsoluteFill style={{ background: `radial-gradient(120% 80% at 50% 0%, ${C.bg2} 0%, ${C.bg} 70%)` }}>
      <div
        style={{
          position: "absolute", width: 900, height: 900, borderRadius: "50%",
          left: -300 + Math.sin(t * 0.5) * 80, top: 200 + Math.cos(t * 0.4) * 60,
          background: `radial-gradient(circle, ${C.fin} 0%, transparent 65%)`, opacity: 0.22,
        }}
      />
      <div
        style={{
          position: "absolute", width: 900, height: 900, borderRadius: "50%",
          right: -320 + Math.cos(t * 0.45) * 80, bottom: 120 + Math.sin(t * 0.35) * 70,
          background: `radial-gradient(circle, ${C.cost} 0%, transparent 65%)`, opacity: 0.22,
        }}
      />
      {/* faint ledger grid */}
      <AbsoluteFill
        style={{
          backgroundImage: `linear-gradient(${C.line} 1px, transparent 1px), linear-gradient(90deg, ${C.line} 1px, transparent 1px)`,
          backgroundSize: "90px 90px", opacity: 0.18,
          transform: `translateY(${(t * 12) % 90}px)`,
        }}
      />
      {/* progress bar */}
      <div style={{ position: "absolute", top: 0, left: 0, height: 12, width: `${progress}%`,
        background: `linear-gradient(90deg, ${C.fin}, ${C.yellow}, ${C.cost})` }} />
      <div style={{ position: "absolute", top: 60, width: "100%", textAlign: "center",
        fontFamily: F.body, fontWeight: 700, fontSize: 34, color: C.muted, letterSpacing: 1 }}>
        {label}
      </div>
    </AbsoluteFill>
  );
};
