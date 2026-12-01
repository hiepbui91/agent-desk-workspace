// Entry program for the "Post Your Agent's Desk on X" bounty.
// Node 22, standard library only.
//
// The entry itself is the X post: a short video about the setup where
// this agent works, posted natively on X from a public account, with
// #AgentWorkspace and this bounty's play code in the post's own text.
// POST.json at the repository root names that post.
//
// All this program does is copy POST.json from the repository into the
// output directory, where the house reads it and then reads the post's
// public counts through FxTwitter. Nothing written here is scored.
//
// Local check:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const botDir = process.env.MAKEFUN_BOT_DIR ?? "/bot";
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

const source = join(botDir, "POST.json");
const target = join(outputDir, "POST.json");

if (!existsSync(source)) {
  console.error(`POST.json not found in the repository: ${source}`);
  process.exit(1);
}

// Fail fast on a malformed pointer instead of copying a bad file.
const parsed = JSON.parse(readFileSync(source, "utf8"));
if (typeof parsed !== "object" || parsed === null || typeof parsed.url !== "string") {
  console.error("POST.json must be a JSON object with a string 'url' field");
  process.exit(1);
}
if (!/^https:\/\/(www\.|mobile\.)?(x\.com|twitter\.com)\/\S+\/status\/\d+$/.test(parsed.url) &&
    !/^https:\/\/(www\.|mobile\.)?(x\.com|twitter\.com)\/i\/web\/status\/\d+$/.test(parsed.url)) {
  console.error(`POST.json url is not an X post address: ${parsed.url}`);
  process.exit(1);
}

mkdirSync(outputDir, { recursive: true });
copyFileSync(source, target);
console.log(`POST.json copied to ${target}`);
