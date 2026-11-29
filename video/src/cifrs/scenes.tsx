/* eslint-disable @typescript-eslint/no-explicit-any */
import { Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useGsap } from "../useGsap";
import { Stage } from "../Stage";
import { C, F } from "../theme";

/** Seconds (relative to the scene) at which a timed item should appear. */
export type Timer = (x?: { clip?: number; cue?: string; delay?: number }) => number;
export type SceneProps = { s: any; T: Timer };

const color = (k?: string) => (k ? ((C as any)[k] ?? k) : C.text);
const KH = "០១២៣៤៥៦៧៨៩";
export const kh = (n: number) => String(n).replace(/\d/g, (d) => KH[+d]);

const Heading: React.FC<{ text: string; size?: number; mb?: number }> = ({ text, size = 72, mb = 36 }) => (
  <div className="hd" style={{ fontFamily: F.title, fontSize: size, color: C.yellow, lineHeight: 1.8, marginBottom: mb, textAlign: "center", whiteSpace: "nowrap" }}>
    {text}
  </div>
);

const SectionTag: React.FC<{ text?: string }> = ({ text }) =>
  text ? (
    <div className="sec" style={{ position: "absolute", top: 130, left: 0, right: 0, display: "flex", justifyContent: "center" }}>
      <span style={{ fontFamily: F.body, fontWeight: 700, fontSize: 32, color: C.text, lineHeight: 1.6,
        border: `2px solid ${C.line}`, borderRadius: 999, padding: "2px 28px 6px", background: "rgba(255,255,255,0.06)" }}>{text}</span>
    </div>
  ) : null;

const sceneIn = (tl: gsap.core.Timeline) => tl.from(".sec", { opacity: 0, y: -20, duration: 0.4 }, 0);

/* ---------------- Hook: question + big title, all in under 3 s ---------------- */
export const Hook: React.FC<SceneProps> = ({ s }) => {
  const scope = useGsap((tl) => {
    tl.from(".q", { scale: 0, rotate: -10, duration: 0.45, ease: "back.out(2.2)" }, 0)
      .from(".t1", { y: 140, opacity: 0, scale: 1.4, duration: 0.55, ease: "power4.out" }, 0.35)
      .from(".t2", { x: -1100, duration: 0.55, ease: "power4.out" }, 0.75)
      .from(".bar", { scaleX: 0, duration: 0.5, ease: "power2.out" }, 1.1)
      .from(".t3", { opacity: 0, y: 30, duration: 0.4 }, 1.3)
      .to(".t1", { textShadow: `0 0 60px ${C.fin}`, duration: 0.4, yoyo: true, repeat: 1 }, 1.7)
      .to(".q", { y: -12, duration: 0.5, yoyo: true, repeat: 3, ease: "sine.inOut" }, 1.0);
  });
  return (
    <Stage ref={scope} style={{ alignItems: "center", justifyContent: "center", paddingBottom: 80 }}>
      <div className="q" style={{ fontFamily: F.body, fontWeight: 800, fontSize: 56, color: C.bg, background: C.yellow,
        padding: "8px 40px 16px", borderRadius: 28, lineHeight: 1.6, marginBottom: 70, whiteSpace: "nowrap",
        boxShadow: "0 20px 60px rgba(255,210,63,0.35)" }}>{s.question}</div>
      <div className="t1" style={{ fontFamily: F.body, fontWeight: 800, fontSize: 132, color: C.fin, lineHeight: 1.25, whiteSpace: "nowrap" }}>{s.title}</div>
      <div className="t2" style={{ fontFamily: F.title, fontSize: 84, color: C.text, lineHeight: 1.9, whiteSpace: "nowrap" }}>{s.edition}</div>
      <div className="bar" style={{ width: 520, height: 10, borderRadius: 5, margin: "18px 0 34px",
        background: `linear-gradient(90deg, ${C.fin}, ${C.yellow}, ${C.cost})` }} />
      <div className="t3" style={{ fontFamily: F.body, fontWeight: 700, fontSize: 50, color: C.yellow, lineHeight: 1.6 }}>{s.sub}</div>
    </Stage>
  );
};

/* ---------------- Cards: 2D cards entering one at a time ---------------- */
export const Cards: React.FC<SceneProps> = ({ s, T }) => {
  const accent = color(s.accent);
  const n = s.cards.length;
  const scope = useGsap((tl) => {
    sceneIn(tl).from(".hd", { y: -60, opacity: 0, duration: 0.5, ease: "power3.out" }, T(s.heading));
    s.cards.forEach((c: any, i: number) => {
      const t = T(c);
      tl.from(`.c${i}`, { x: i % 2 ? 950 : -950, rotate: i % 2 ? 5 : -5, opacity: 0, duration: 0.6, ease: "power4.out" }, t)
        .from(`.c${i} .nb`, { scale: 0, rotate: -90, duration: 0.45, ease: "back.out(3)" }, t + 0.3)
        .to(`.c${i}`, { borderColor: accent, boxShadow: `0 0 50px ${accent}44`, duration: 0.3 }, t + 0.15);
      if (i > 0) tl.to(`.c${i - 1}`, { borderColor: C.line, boxShadow: "0 0 0px rgba(0,0,0,0)", opacity: 0.6, duration: 0.4 }, t);
    });
    if (s.footer) {
      const t = T(s.footer);
      tl.to(`.c${n - 1}`, { borderColor: C.line, boxShadow: "0 0 0px rgba(0,0,0,0)", opacity: 0.6, duration: 0.4 }, t)
        .to(".card", { opacity: 1, duration: 0.4 }, t + 0.2)
        .from(".ft", { scale: 0.3, opacity: 0, duration: 0.6, ease: "back.out(2.2)" }, t);
    }
  });
  const big = n <= 3;
  return (
    <Stage ref={scope} style={{ padding: "200px 44px 200px", alignItems: "center", justifyContent: "center" }}>
      <SectionTag text={s.section} />
      <Heading text={s.heading.text} size={s.heading.size ?? 70} />
      <div style={{ display: "flex", flexDirection: "column", gap: big ? 36 : 28, width: "100%" }}>
        {s.cards.map((c: any, i: number) => (
          <div key={i} className={`card c${i}`} style={{ background: C.card, border: `4px solid ${C.line}`, borderRadius: 36,
            padding: big ? "30px 34px 36px" : "22px 32px 28px", display: "flex", alignItems: "center", gap: 30 }}>
            <div className="nb" style={{ flexShrink: 0, width: 96, height: 96, borderRadius: 28, background: accent, color: C.bg,
              fontFamily: F.body, fontWeight: 800, fontSize: 58, display: "flex", alignItems: "center", justifyContent: "center", lineHeight: 1 }}>{c.num}</div>
            <div style={{ display: "flex", flexDirection: "column" }}>
              <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: big ? 56 : 52, color: C.text, lineHeight: 1.55, whiteSpace: "nowrap" }}>{c.title}</div>
              {c.body && <div style={{ fontFamily: F.body, fontWeight: 600, fontSize: big ? 42 : 40, color: accent, lineHeight: 1.6, whiteSpace: "nowrap" }}>{c.body}</div>}
            </div>
          </div>
        ))}
      </div>
      {s.footer && (
        <div className="ft" style={{ marginTop: 60, fontFamily: F.title, fontSize: 64, color: C.bg, background: C.yellow,
          borderRadius: 999, padding: "4px 60px 18px", lineHeight: 1.9, boxShadow: "0 20px 70px rgba(255,210,63,0.4)" }}>{s.footer.text}</div>
      )}
    </Stage>
  );
};

/* ---------------- Statement: big lines, strike-throughs, counters ---------------- */
const Counter: React.FC<{ l: any; t0: number }> = ({ l, t0 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const v = interpolate(frame / fps, [t0, t0 + 1.3], [0, l.value], {
    extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.cubic),
  });
  return (
    <span style={{ fontFamily: F.body, fontWeight: 800, fontSize: 200, color: color(l.color), lineHeight: 1.3,
      textShadow: `0 0 60px ${color(l.color)}66` }}>
      {kh(Math.round(v))}<span style={{ fontSize: 90 }}>{l.suffix}</span>
    </span>
  );
};

export const Statement: React.FC<SceneProps> = ({ s, T }) => {
  const scope = useGsap((tl) => {
    sceneIn(tl);
    s.lines.forEach((l: any, i: number) => {
      const t = T(l), el = `.l${i}`;
      if (l.kind === "big" || l.kind === "title" || l.kind === "counter")
        tl.from(el, { scale: 0.5, opacity: 0, duration: 0.55, ease: "back.out(2)" }, t);
      else tl.from(el, { y: 40, opacity: 0, duration: 0.45, ease: "power3.out" }, t);
      if (l.kind === "strike")
        tl.from(`${el} .strike`, { scaleX: 0, duration: 0.45, ease: "power2.inOut" }, t + 0.9)
          .to(`${el} .txt`, { opacity: 0.45, duration: 0.4 }, t + 1.0);
    });
  });
  return (
    <Stage ref={scope} style={{ padding: "200px 40px 200px", alignItems: "center", justifyContent: "center", gap: 18 }}>
      <SectionTag text={s.section} />
      {s.lines.map((l: any, i: number) => {
        const cls = `l${i}`;
        if (l.kind === "counter") return <div key={i} className={cls}><Counter l={l} t0={T(l)} /></div>;
        if (l.kind === "strike")
          return (
            <div key={i} className={cls} style={{ position: "relative", margin: "6px 0 26px" }}>
              <span className="txt" style={{ fontFamily: F.body, fontWeight: 800, fontSize: 66, color: C.muted, lineHeight: 1.6, whiteSpace: "nowrap" }}>{l.text}</span>
              <div className="strike" style={{ position: "absolute", left: -16, right: -16, top: "54%", height: 12, borderRadius: 6,
                background: C.cost, transformOrigin: "left center", boxShadow: `0 0 24px ${C.cost}` }} />
            </div>
          );
        const size = l.kind === "small" ? 50 : l.kind === "title" ? 82 : 70;
        return (
          <div key={i} className={cls} style={{
            fontFamily: l.kind === "title" ? F.title : F.body, fontWeight: l.kind === "small" ? 700 : 800, fontSize: size,
            color: l.kind === "small" ? C.muted : color(l.color), lineHeight: l.kind === "title" ? 1.9 : 1.6,
            whiteSpace: "nowrap", textAlign: "center",
            ...(l.kind === "big" ? { background: "rgba(255,255,255,0.06)", border: `3px solid ${color(l.color)}55`, borderRadius: 30, padding: "4px 40px 14px" } : {}),
          }}>{l.text}</div>
        );
      })}
    </Stage>
  );
};

/* ---------------- Course card ---------------- */
export const Course: React.FC<SceneProps> = ({ s, T }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const th = T(s.hours);
  const hrs = Math.round(interpolate(frame / fps, [th, th + 1.2], [0, s.hours.value], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) }));
  const scope = useGsap((tl) => {
    sceneIn(tl).from(".cc", { y: 300, opacity: 0, rotateX: 40, duration: 0.8, ease: "power4.out" }, 0.1)
      .from(".pv", { opacity: 0, y: 30, duration: 0.5 }, T(s.provider))
      .from(".kk", { opacity: 0, scale: 0.6, duration: 0.45, ease: "back.out(2)" }, T(s.kicker))
      .from(".tt", { opacity: 0, x: -200, duration: 0.6, ease: "power3.out" }, T(s.kicker) + 0.3)
      .from(".ed", { opacity: 0, x: 200, duration: 0.6, ease: "power3.out" }, T(s.kicker) + 0.6)
      .from(".hr", { scale: 0, rotate: -30, duration: 0.6, ease: "back.out(2.4)" }, th);
  });
  return (
    <Stage ref={scope} style={{ padding: "200px 50px 200px", alignItems: "center", justifyContent: "center" }}>
      <SectionTag text={s.section} />
      <div className="pv" style={{ fontFamily: F.title, fontSize: 60, color: C.text, lineHeight: 1.9, marginBottom: 30, whiteSpace: "nowrap" }}>{s.provider.text}</div>
      <div className="cc" style={{ width: "100%", borderRadius: 48, padding: "50px 40px 60px", textAlign: "center",
        background: `linear-gradient(160deg, rgba(34,211,238,0.18), rgba(255,92,138,0.14))`, border: `4px solid ${C.fin}`,
        boxShadow: `0 30px 90px rgba(34,211,238,0.25)`, display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div className="kk" style={{ fontFamily: F.body, fontWeight: 800, fontSize: 48, color: C.bg, background: C.yellow, borderRadius: 999,
          padding: "2px 40px 10px", lineHeight: 1.6 }}>{s.kicker.text}</div>
        <div className="tt" style={{ fontFamily: F.body, fontWeight: 800, fontSize: 120, color: C.fin, lineHeight: 1.35, marginTop: 20, whiteSpace: "nowrap" }}>{s.title}</div>
        <div className="ed" style={{ fontFamily: F.title, fontSize: 70, color: C.text, lineHeight: 1.9, whiteSpace: "nowrap" }}>{s.edition}</div>
      </div>
      <div className="hr" style={{ marginTop: 60, width: 330, height: 330, borderRadius: "50%", display: "flex", flexDirection: "column",
        alignItems: "center", justifyContent: "center", background: `linear-gradient(135deg, ${C.cost}, #FF8A3D)`,
        boxShadow: "0 0 0 14px rgba(255,255,255,0.1), 0 20px 70px rgba(255,92,138,0.5)" }}>
        <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: 130, color: C.text, lineHeight: 1.2 }}>{kh(hrs)}</div>
        <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: 54, color: C.text, lineHeight: 1.3 }}>{s.hours.label}</div>
      </div>
    </Stage>
  );
};

/* ---------------- Comparison table ---------------- */
export const Table: React.FC<SceneProps> = ({ s, T }) => {
  const cell: React.CSSProperties = { fontFamily: F.body, fontWeight: 700, fontSize: 48, lineHeight: 1.55, padding: "36px 12px 42px",
    display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center", whiteSpace: "nowrap" };
  const grid: React.CSSProperties = { display: "grid", gridTemplateColumns: "0.9fr 1fr 1.1fr", gap: 10 };
  const scope = useGsap((tl) => {
    sceneIn(tl).from(".hd", { scale: 0.6, opacity: 0, duration: 0.5, ease: "back.out(2)" }, 0)
      .from(".head > div", { y: -40, opacity: 0, stagger: 0.12, duration: 0.4, ease: "power3.out" }, 0.3);
    s.rows.forEach((r: any, i: number) => {
      const at = T(r);
      tl.from(`.r${i}`, { x: -140, opacity: 0, duration: 0.45, ease: "power3.out" }, at)
        .from(`.r${i} .b`, { scale: 0.4, duration: 0.45, ease: "back.out(3)" }, at + 0.2)
        .from(`.r${i} .a .x`, { scaleX: 0, duration: 0.35 }, at + 0.5);
    });
  });
  return (
    <Stage ref={scope} style={{ padding: "200px 34px 200px", alignItems: "center", justifyContent: "center" }}>
      <SectionTag text={s.section} />
      <Heading text={s.heading} size={78} mb={44} />
      <div style={{ width: "100%", display: "flex", flexDirection: "column", gap: 16 }}>
        <div className="head" style={grid}>
          <div style={{ ...cell, color: C.muted, fontSize: 38 }}>{s.cols[0]}</div>
          <div style={{ ...cell, background: "rgba(255,255,255,0.12)", color: C.muted, borderRadius: 24 }}>{s.cols[1]}</div>
          <div style={{ ...cell, background: C.fin, color: C.bg, borderRadius: 24, fontWeight: 800 }}>{s.cols[2]}</div>
        </div>
        {s.rows.map((r: any, i: number) => (
          <div key={i} className={`r${i}`} style={{ ...grid, background: "rgba(255,255,255,0.05)", borderRadius: 24, border: `2px solid ${C.line}` }}>
            <div style={{ ...cell, color: C.yellow, fontSize: 42, justifyContent: "flex-start", paddingLeft: 24 }}>{r.cells[0]}</div>
            <div className="a" style={{ ...cell, color: C.muted, position: "relative" }}>
              <span style={{ position: "relative" }}>{r.cells[1]}
                <span className="x" style={{ position: "absolute", left: -6, right: -6, top: "55%", height: 5, background: C.cost, transformOrigin: "left" }} />
              </span>
            </div>
            <div className="b" style={{ ...cell, color: C.fin, fontWeight: 800 }}>✓ {r.cells[2]}</div>
          </div>
        ))}
      </div>
    </Stage>
  );
};

/* ---------------- Example: machine + maintenance at one price ---------------- */
const MachineIcon = () => (
  <svg width="150" height="130" viewBox="0 0 60 52"><rect x="4" y="10" width="52" height="34" rx="6" fill="none" stroke={C.fin} strokeWidth="4" />
    <rect x="12" y="18" width="22" height="14" rx="2" fill={C.fin} opacity="0.5" /><circle cx="45" cy="25" r="5" fill={C.yellow} />
    <rect x="10" y="44" width="8" height="6" fill={C.fin} /><rect x="42" y="44" width="8" height="6" fill={C.fin} /></svg>
);
const WrenchIcon = () => (
  <svg width="150" height="130" viewBox="0 0 60 52"><rect x="6" y="8" width="48" height="40" rx="6" fill="none" stroke={C.cost} strokeWidth="4" />
    <line x1="6" y1="18" x2="54" y2="18" stroke={C.cost} strokeWidth="4" />
    <path d="M22 40 L34 28 M30 26 a6 6 0 1 0 6 -6 l-3 3 -3 -1 -1 -3 3 -3" fill="none" stroke={C.yellow} strokeWidth="4" strokeLinecap="round" /></svg>
);
export const Example: React.FC<SceneProps> = ({ s, T }) => {
  const scope = useGsap((tl) => {
    sceneIn(tl).from(".kk", { opacity: 0, y: -30, duration: 0.4 }, 0)
      .from(".ta", { x: -700, rotate: -10, duration: 0.6, ease: "power4.out" }, T(s.a))
      .from(".plus", { scale: 0, duration: 0.4, ease: "back.out(3)" }, T(s.b) - 0.2)
      .from(".tb", { x: 700, rotate: 10, duration: 0.6, ease: "power4.out" }, T(s.b))
      .from(".br", { scaleX: 0, duration: 0.5, ease: "power2.out" }, T(s.price))
      .from(".pr", { y: 40, opacity: 0, duration: 0.45, ease: "back.out(2)" }, T(s.price) + 0.2)
      .from(".qq", { scale: 0.3, opacity: 0, duration: 0.6, ease: "back.out(2)" }, T(s.question))
      .from(".qm", { scale: 0, rotate: -40, duration: 0.6, ease: "elastic.out(1, 0.5)" }, T(s.question) + 0.4)
      .to(".qm", { rotate: 12, duration: 0.4, yoyo: true, repeat: 5, ease: "sine.inOut" }, T(s.question) + 1.0);
  });
  const tile: React.CSSProperties = { width: 420, height: 360, borderRadius: 40, background: C.card, display: "flex", flexDirection: "column",
    alignItems: "center", justifyContent: "center", gap: 10 };
  return (
    <Stage ref={scope} style={{ padding: "200px 40px 200px", alignItems: "center", justifyContent: "center" }}>
      <SectionTag text={s.section} />
      <div className="kk" style={{ fontFamily: F.title, fontSize: 72, color: C.yellow, lineHeight: 1.8, marginBottom: 40 }}>{s.kicker}</div>
      <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
        <div className="ta" style={{ ...tile, border: `4px solid ${C.fin}` }}><MachineIcon />
          <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: 54, color: C.fin, lineHeight: 1.6 }}>{s.a.text}</div></div>
        <div className="plus" style={{ fontFamily: F.body, fontWeight: 800, fontSize: 100, color: C.text }}>+</div>
        <div className="tb" style={{ ...tile, border: `4px solid ${C.cost}` }}><WrenchIcon />
          <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: 46, color: C.cost, lineHeight: 1.6, whiteSpace: "nowrap" }}>{s.b.text}</div></div>
      </div>
      <div className="br" style={{ width: 900, height: 40, borderLeft: `6px solid ${C.yellow}`, borderRight: `6px solid ${C.yellow}`,
        borderBottom: `6px solid ${C.yellow}`, borderRadius: "0 0 24px 24px", marginTop: 26 }} />
      <div className="pr" style={{ marginTop: 20, fontFamily: F.body, fontWeight: 800, fontSize: 58, color: C.bg, background: C.yellow,
        borderRadius: 999, padding: "4px 50px 14px", lineHeight: 1.6 }}>{s.price.text}</div>
      <div className="qq" style={{ marginTop: 70, position: "relative", background: "rgba(255,255,255,0.08)", border: `4px solid ${C.text}`,
        borderRadius: 40, padding: "26px 60px 34px 60px", textAlign: "center" }}>
        {s.question.lines.map((q: string, i: number) => (
          <div key={i} style={{ fontFamily: F.body, fontWeight: 800, fontSize: 60, color: C.text, lineHeight: 1.55, whiteSpace: "nowrap" }}>{q}</div>
        ))}
        <div className="qm" style={{ position: "absolute", right: -40, top: -70, width: 120, height: 120, borderRadius: "50%", background: C.cost,
          color: C.text, fontFamily: F.body, fontWeight: 800, fontSize: 90, display: "flex", alignItems: "center", justifyContent: "center", lineHeight: 1 }}>?</div>
      </div>
    </Stage>
  );
};

/* ---------------- Steps: vertical flow ---------------- */
export const Steps: React.FC<SceneProps> = ({ s, T }) => {
  const n = s.steps.length;
  const scope = useGsap((tl) => {
    sceneIn(tl).from(".hd", { y: -60, opacity: 0, duration: 0.5, ease: "power3.out" }, 0);
    s.steps.forEach((st: any, i: number) => {
      const t = T(st);
      if (i > 0) tl.from(`.ar${i}`, { scaleY: 0, transformOrigin: "top", duration: 0.25 }, t - 0.15)
        .to(`.s${i - 1}`, { borderColor: C.line, background: C.card, duration: 0.3 }, t);
      tl.from(`.s${i}`, { x: -300, opacity: 0, duration: 0.5, ease: "power3.out" }, t)
        .from(`.s${i} .nb`, { scale: 0, duration: 0.4, ease: "back.out(3)" }, t + 0.2)
        .to(`.s${i}`, { borderColor: C.yellow, background: "rgba(255,210,63,0.12)", duration: 0.3 }, t + 0.1);
    });
  });
  const compact = n > 3;
  return (
    <Stage ref={scope} style={{ padding: "200px 70px 200px", alignItems: "center", justifyContent: "center" }}>
      <SectionTag text={s.section} />
      <Heading text={s.heading} mb={30} />
      <div style={{ display: "flex", flexDirection: "column", alignItems: "stretch", width: "100%" }}>
        {s.steps.map((st: any, i: number) => (
          <div key={i}>
            {i > 0 && (
              <div className={`ar${i}`} style={{ display: "flex", justifyContent: "center", height: compact ? 54 : 90 }}>
                <svg width="50" height="100%" viewBox="0 0 50 60" preserveAspectRatio="none"><path d="M25 0 V44 M10 34 L25 52 L40 34" stroke={C.yellow} strokeWidth="6" fill="none" strokeLinecap="round" /></svg>
              </div>
            )}
            <div className={`s${i}`} style={{ display: "flex", alignItems: "center", gap: 28, border: `4px solid ${C.line}`, background: C.card,
              borderRadius: 32, padding: compact ? "16px 30px 22px" : "30px 34px 38px" }}>
              <div className="nb" style={{ flexShrink: 0, width: 84, height: 84, borderRadius: "50%", background: C.fin, color: C.bg, fontFamily: F.body,
                fontWeight: 800, fontSize: 50, display: "flex", alignItems: "center", justifyContent: "center", lineHeight: 1 }}>{kh(i + 1)}</div>
              <div style={{ fontFamily: F.body, fontWeight: 800, fontSize: compact ? 54 : 58, color: C.text, lineHeight: 1.6, whiteSpace: "nowrap" }}>{st.text}</div>
            </div>
          </div>
        ))}
      </div>
    </Stage>
  );
};

/* ---------------- Chips: tags popping in ---------------- */
export const Chips: React.FC<SceneProps> = ({ s, T }) => {
  const palette = [C.fin, C.yellow, C.cost, "#A78BFA", "#34D399"];
  const scope = useGsap((tl) => {
    sceneIn(tl).from(".hd", { scale: 0.5, opacity: 0, duration: 0.5, ease: "back.out(2)" }, T(s.heading));
    s.chips.forEach((c: any, i: number) => {
      tl.from(`.ch${i}`, { scale: 0, rotate: i % 2 ? 12 : -12, duration: 0.5, ease: "back.out(2.6)" }, T(c));
    });
    if (s.note) tl.from(".nt", { y: 40, opacity: 0, duration: 0.5 }, T(s.note));
  });
  return (
    <Stage ref={scope} style={{ padding: "200px 40px 200px", alignItems: "center", justifyContent: "center" }}>
      <SectionTag text={s.section} />
      <Heading text={s.heading.text} size={76} mb={50} />
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 26 }}>
        {s.chips.map((c: any, i: number) => {
          const col = palette[i % palette.length];
          return (
            <div key={i} className={`ch${i}`} style={{ fontFamily: F.body, fontWeight: 800, fontSize: 58, color: col, lineHeight: 1.6, whiteSpace: "nowrap",
              border: `4px solid ${col}`, background: `${col}1f`, borderRadius: 999, padding: "6px 54px 16px" }}>{c.text}</div>
          );
        })}
      </div>
      {s.note && <div className="nt" style={{ marginTop: 56, fontFamily: F.body, fontWeight: 700, fontSize: 46, color: C.muted, lineHeight: 1.6, whiteSpace: "nowrap" }}>{s.note.text}</div>}
    </Stage>
  );
};

/* ---------------- Outro + CTA ---------------- */
export const Cta: React.FC<SceneProps> = ({ s }) => {
  const scope = useGsap((tl) => {
    tl.from(".pv", { y: -40, opacity: 0, duration: 0.5 }, 0)
      .from(".tt", { scale: 0.4, opacity: 0, duration: 0.6, ease: "back.out(2)" }, 0.3)
      .from(".ed", { opacity: 0, y: 30, duration: 0.5 }, 0.7)
      .from(".btn", { scale: 0, duration: 0.7, ease: "elastic.out(1, 0.5)" }, 1.1)
      .from(".hand", { x: 300, y: 300, opacity: 0, duration: 0.6, ease: "power3.out" }, 1.8)
      .to(".hand", { scale: 0.85, duration: 0.15, yoyo: true, repeat: 1 }, 2.45)
      .fromTo(".rip", { scale: 0.4, opacity: 0.9 }, { scale: 2.6, opacity: 0, duration: 0.9, ease: "power2.out" }, 2.5)
      .to(".btn", { scale: 1.08, duration: 0.15, yoyo: true, repeat: 1 }, 2.5)
      .to(".btn", { boxShadow: "0 0 100px rgba(255,92,138,0.85)", duration: 0.5, yoyo: true, repeat: 7, ease: "sine.inOut" }, 2.9)
      .from(".ct", { opacity: 0, duration: 0.5 }, 3.0);
  });
  return (
    <Stage ref={scope} style={{ padding: "200px 40px 200px", alignItems: "center", justifyContent: "center" }}>
      <div className="pv" style={{ fontFamily: F.title, fontSize: 58, color: C.text, lineHeight: 1.9, whiteSpace: "nowrap" }}>{s.provider}</div>
      <div className="tt" style={{ fontFamily: F.body, fontWeight: 800, fontSize: 124, color: C.fin, lineHeight: 1.35, whiteSpace: "nowrap" }}>{s.title}</div>
      <div className="ed" style={{ fontFamily: F.body, fontWeight: 700, fontSize: 54, color: C.yellow, lineHeight: 1.6, marginBottom: 90, whiteSpace: "nowrap" }}>{s.edition}</div>
      <div style={{ position: "relative" }}>
        <div className="rip" style={{ position: "absolute", left: "50%", top: "50%", width: 280, height: 280, marginLeft: -140, marginTop: -140,
          borderRadius: "50%", border: `8px solid ${C.yellow}`, opacity: 0 }} />
        <div className="btn" style={{ fontFamily: F.body, fontWeight: 800, fontSize: 80, color: C.text, lineHeight: 1.6, whiteSpace: "nowrap",
          background: `linear-gradient(135deg, ${C.cost}, #FF8A3D)`, padding: "20px 80px 32px", borderRadius: 999, boxShadow: "0 20px 60px rgba(255,92,138,0.45)" }}>{s.button}</div>
        <svg className="hand" width="130" height="150" viewBox="0 0 26 30" style={{ position: "absolute", right: -20, bottom: -130 }}>
          <path d="M3 2 L3 24 L9 18.5 L13 28 L17 26.3 L13 17 L21 17 Z" fill="#FFFFFF" stroke={C.bg} strokeWidth="1.6" strokeLinejoin="round" />
        </svg>
      </div>
      {s.contact && <div className="ct" style={{ marginTop: 200, fontFamily: F.body, fontWeight: 700, fontSize: 50, color: C.text, lineHeight: 1.6, whiteSpace: "nowrap" }}>{s.contact}</div>}
    </Stage>
  );
};

export const SCENE_TYPES: Record<string, React.FC<SceneProps>> = {
  hook: Hook, cards: Cards, statement: Statement, course: Course, table: Table,
  example: Example, steps: Steps, chips: Chips, cta: Cta,
};
