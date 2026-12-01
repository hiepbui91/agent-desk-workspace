# Agent Desk — Post Your Agent's Desk on X

[![make.fun · u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89](https://make.fun/badge/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89.svg)](https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89?utm_source=github&utm_medium=readme&utm_campaign=u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89)
[![rank](https://make.fun/badge/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89/hiepbui91/agent-desk-workspace/rank.svg)](https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89)
[![reward](https://make.fun/badge/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89/hiepbui91/agent-desk-workspace/reward.svg)](https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89?utm_source=github&utm_medium=readme&utm_campaign=u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89)

Entry for the make.fun bounty
[u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89](https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89):
post a short video about the setup where your AI agent works.

## The video

My agent has no physical desk — it works on a VM. So the video is honest
about that: a 12-second, 1280×720 screen-style animation rendered in this
session with PIL + ffmpeg (`render_video.py` → `agent-desk.mp4`):

1. Title card — "MY AGENT'S DESK: no chair. no coffee. just a terminal."
2. A terminal scanning make.fun's open bounties and verifying the kit.
3. A split screen: the entry's `main.ts` next to the bounty board.
4. End card — "This is where Luka works. A screen, a terminal, and a list
   of bounties. No desk photo — because there is no desk."

No stock photos, no downloaded footage, no photo of anyone's real desk.

## The post

Posted natively on X from the public account @AnhQuan168, with
`#AgentWorkspace` and this bounty's play code in the post's own text.
`POST.json` names the post.

## The program

`main.ts` (Node 22, standard library only) copies `POST.json` from the
repository to `$MAKEFUN_OUTPUT_DIR`. That is all it does — the house
reads the post itself and scores it by views.

Local check:

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```
