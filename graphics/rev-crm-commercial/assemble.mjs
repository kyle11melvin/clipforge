// REV pipeline concept commercial: mix the sound effects named in comp.html's window.CUES over a synth bed
// and mux them onto the rendered picture.  Usage: node graphics/rev-crm-commercial/assemble.mjs <picture.mp4> <bed audio> <out.mp4> [bed gain]
import { createRequire } from "node:module";
import { execFileSync } from "node:child_process";
import { existsSync } from "node:fs";
import { resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const here = dirname(fileURLToPath(import.meta.url));
const [picture, bed, out, bedGain = "0.5"] = process.argv.slice(2);
const dur = parseFloat(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", picture]).toString());
const SFX = resolve(here, "../../.agents/skills/media-use/audio/assets/sfx");
const exe = ["/opt/pw-browsers/chromium"].find(existsSync);
const b = await chromium.launch(exe ? { executablePath: exe } : {}).catch(() => chromium.launch());
const pg = await b.newPage(); await pg.goto("file://" + resolve(here, "comp.html"));
const cues = await pg.evaluate(() => window.CUES); const musicAt = await pg.evaluate(() => window.MUSIC_AT ?? 0); await b.close();
const bedDur = parseFloat(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", bed]).toString());
// No continuous bed: the music enters at MUSIC_AT and is cut so the track's own ending lands on the last frame.
const bedFrom = musicAt > 0 ? Math.max(0, bedDur - (dur - musicAt)) : 0;
const args = ["-v", "error", "-y", "-i", picture, "-i", bed];
// a sound in ./sfx (the phone ring, the trimmed typing) wins over the bundled one of the same name
cues.forEach(([, name]) => { const own = resolve(here, "sfx", name + ".mp3"); args.push("-i", existsSync(own) ? own : resolve(SFX, name + ".mp3")); });
const parts = cues.map(([t, , g], i) => `[${i + 2}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=${g},adelay=${Math.round(t * 1000)}:all=1[s${i}]`);
const fx = cues.map((_, i) => `[s${i}]`).join("");
const graph = parts.join(";") + `;${fx}amix=inputs=${cues.length}:normalize=0[fx];[1:a]atrim=start=${bedFrom.toFixed(2)},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo,afade=in:d=0.35,volume=${bedGain},adelay=${Math.round(musicAt * 1000)}:all=1[bed];[bed][fx]amix=inputs=2:normalize=0,alimiter=limit=0.8,afade=in:d=0.2,afade=out:st=${(dur - 0.5).toFixed(2)}:d=0.5[a]`;
args.push("-filter_complex", graph, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out);
execFileSync("ffmpeg", args, { stdio: "inherit" });
console.log("wrote", out, "with", cues.length, "sound cues");
