// Generates Khmer voiceover clips with edge-tts and writes src/timeline.json
// (clip durations in frames) so every scene is timed to its narration.
import { execFileSync } from "node:child_process";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";

const FPS = 30;
const PAD = 0.45; // seconds of breathing room after each clip
const c = JSON.parse(readFileSync("src/content.json", "utf8"));
mkdirSync("public/audio", { recursive: true });

const clips = [
  ["hook", c.hook.narration, c.hook.rate],
  ...c.points.map((p, i) => [`point${i + 1}`, p.narration]),
  ["tableIntro", c.table.intro],
  ...c.table.rows.map((r, i) => [`row${i + 1}`, r.narration]),
  ["outro", c.outro.narration],
];

const env = { ...process.env, SSL_CERT_FILE: process.env.SSL_CERT_FILE || "/root/.ccr/ca-bundle.crt" };
const proxy = process.env.https_proxy || process.env.HTTPS_PROXY;
const timeline = {};
for (const [id, text, rate = c.rate] of clips) {
  const out = `public/audio/${id}.mp3`;
  const args = ["--voice", c.voice, `--rate=${rate}`, "--text", text, "--write-media", out];
  if (proxy) args.push("--proxy", proxy);
  execFileSync("edge-tts", args, { env, stdio: "inherit" });
  const sec = parseFloat(
    execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]).toString()
  );
  timeline[id] = { file: `audio/${id}.mp3`, frames: Math.ceil((sec + PAD) * FPS) };
  console.log(id, sec.toFixed(2) + "s");
}
writeFileSync("src/timeline.json", JSON.stringify(timeline, null, 2));
