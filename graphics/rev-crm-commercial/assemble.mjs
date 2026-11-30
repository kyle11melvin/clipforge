// REV pipeline concept commercial: mix the sound effects named in comp.html's window.CUES over a synth bed
// and mux them onto the rendered picture.  Usage: node graphics/rev-crm-commercial/assemble.mjs <picture.mp4> <bed.wav> <out.mp4>
import { createRequire } from "node:module";
import { execFileSync } from "node:child_process";
import { existsSync } from "node:fs";
import { resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const here = dirname(fileURLToPath(import.meta.url));
const [picture, bed, out] = process.argv.slice(2);
const SFX = resolve(here, "../../.agents/skills/media-use/audio/assets/sfx");
const exe = ["/opt/pw-browsers/chromium"].find(existsSync);
const b = await chromium.launch(exe ? { executablePath: exe } : {}).catch(() => chromium.launch());
const pg = await b.newPage(); await pg.goto("file://" + resolve(here, "comp.html"));
const cues = await pg.evaluate(() => window.CUES); await b.close();
const args = ["-v", "error", "-y", "-i", picture, "-i", bed];
cues.forEach(([, name]) => args.push("-i", resolve(SFX, name + ".mp3")));
const parts = cues.map(([t, , g], i) => `[${i + 2}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=${g},adelay=${Math.round(t * 1000)}:all=1[s${i}]`);
const fx = cues.map((_, i) => `[s${i}]`).join("");
const graph = parts.join(";") + `;${fx}amix=inputs=${cues.length}:normalize=0[fx];[1:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.5[bed];[bed][fx]amix=inputs=2:normalize=0,alimiter=limit=0.9,afade=in:d=0.4,afade=out:st=45.3:d=1.2[a]`;
args.push("-filter_complex", graph, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out);
execFileSync("ffmpeg", args, { stdio: "inherit" });
console.log("wrote", out, "with", cues.length, "sound cues");
