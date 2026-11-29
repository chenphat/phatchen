// Khmer voiceover for the CIFRS promo: one clip per script paragraph.
// Writes public/cifrs/<scene>-<i>.mp3 and src/cifrs/timeline.json, and
// checks that every on-screen cue really occurs in its narration clip.
import { execFileSync } from "node:child_process";
import { mkdirSync, readFileSync, writeFileSync, existsSync } from "node:fs";

const FPS = 30;
const PAD = 0.35;
const s = JSON.parse(readFileSync("src/cifrs/script.json", "utf8"));
const only = process.argv[2]; // optional: regenerate a single scene id
mkdirSync("public/cifrs", { recursive: true });

// --- validate cues
const errs = [];
const walk = (sc, o) => {
  if (!o || typeof o !== "object") return;
  if (Array.isArray(o)) return o.forEach((x) => walk(sc, x));
  if (typeof o.cue === "string") {
    const txt = sc.clips[o.clip ?? 0];
    if (!txt || !txt.includes(o.cue)) errs.push(`${sc.id}: cue "${o.cue}" not in clip ${o.clip ?? 0}`);
  }
  Object.values(o).forEach((v) => typeof v === "object" && walk(sc, v));
};
s.scenes.forEach((sc) => walk(sc, sc));
if (errs.length) { console.error(errs.join("\n")); process.exit(1); }

const env = { ...process.env, SSL_CERT_FILE: process.env.SSL_CERT_FILE || "/root/.ccr/ca-bundle.crt" };
const proxy = process.env.https_proxy || process.env.HTTPS_PROXY;
const tlPath = "src/cifrs/timeline.json";
const timeline = existsSync(tlPath) ? JSON.parse(readFileSync(tlPath, "utf8")) : {};
let total = 0;
for (const sc of s.scenes) {
  for (const [i, text] of sc.clips.entries()) {
    const id = `${sc.id}-${i}`;
    const out = `public/cifrs/${id}.mp3`;
    if (!only || only === sc.id || !existsSync(out)) {
      const args = ["--voice", s.voice, `--rate=${s.rate}`, "--text", text, "--write-media", out];
      if (proxy) args.push("--proxy", proxy);
      execFileSync("edge-tts", args, { env, stdio: "inherit" });
    }
    const speech = parseFloat(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]).toString());
    timeline[id] = { file: `cifrs/${id}.mp3`, speech: +speech.toFixed(3), frames: Math.ceil((speech + PAD) * FPS) };
    total += speech + PAD;
    console.log(id.padEnd(14), speech.toFixed(2) + "s");
  }
}
writeFileSync(tlPath, JSON.stringify(timeline, null, 2));
console.log("TOTAL ≈", (total / 60).toFixed(2), "min");
