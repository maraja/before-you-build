<p align="center">
  <img src="assets/banner.png" alt="Before You Build: your AI agent interviews you first, then it builds" width="100%">
</p>

<p align="center">
  <b>Make your AI agent ask you the right questions before it writes a single line of code.</b>
</p>

<p align="center">
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude_Code-skill-293D32?style=flat-square">
  <img alt="claude.ai" src="https://img.shields.io/badge/claude.ai-upload-293D32?style=flat-square">
  <img alt="Codex" src="https://img.shields.io/badge/Codex-skill-293D32?style=flat-square">
  <img alt="Antigravity" src="https://img.shields.io/badge/Antigravity-skill-293D32?style=flat-square">
  <img alt="Any chat app" src="https://img.shields.io/badge/any_chat_app-prompt-D2A24A?style=flat-square">
  <img alt="Free" src="https://img.shields.io/badge/price-free-D2A24A?style=flat-square">
</p>

---

## 🤔 Why this exists

AI can build almost anything now. What it can't do is guess how your business works, who your users are, or which decisions will be expensive to change later. Most AI-built apps go wrong right there, in the first prompt.

When I built Nightcap I didn't write a single line of the code myself. What I did do was a lot of thinking before the agent built anything, and honestly, not quite enough of it. This kit is that thinking, turned into an interview your agent runs with you, so you can do all of it on day one.

> 💬 In my experience, a really well-crafted first prompt gets you about 90% of the way there.

## 🎬 See it in action

<p align="center">
  <img src="assets/film.gif" alt="A dry run: the dog walker says they've double booked twice this year, and the agent's play-back says the app fixes it" width="100%">
</p>

<p align="center"><sub>From the Before You Build film: a real dry run, replayed. The dog walker mentions double bookings; two questions later the agent ties a decision back to it.</sub></p>

## ⚡ Quick start

| You use… | Do this |
|---|---|
| 🟠 **Claude Code** | `mkdir -p ~/.claude/skills && cp -R skill/before-you-build ~/.claude/skills/`, then say "I want to build…" |
| 💬 **claude.ai or the Claude desktop app** | Upload `before-you-build-skill.zip` (in `dist/` on GitHub) in **Customize → Skills** ([steps](#claudeai-and-the-claude-desktop-app)) |
| 🧩 **Codex or Antigravity** | Copy `skill/before-you-build` into `.agents/skills/` ([steps](#-install-the-skill)) |
| 📋 **ChatGPT, Gemini, an app builder, anything** | Paste the prompt from [`PROMPT.md`](PROMPT.md) into a new chat |

## 🧭 How it works

<p align="center"><img src="assets/how.png" alt="How it works in five steps: say what you want to build, answer 13 rounds, get one build brief, say yes build it, it builds milestone by milestone" width="100%"></p>

The last step is a real gate. It asks what's missing, makes your changes and shows you what changed, and it only starts on a clear "yes, build it":

```mermaid
flowchart LR
  A["📋 The build brief"] --> B{"Your reply"}
  B -- "What's missing is…" --> C["✏️ It makes the changes<br/>and shows what changed"]
  B -- "Looks good, but…" --> C
  C --> B
  B -- "yes, build it" --> D["🛠️ Milestone 1"]
  classDef card fill:#FBFAF7,stroke:#D6D6D0,color:#23241E
  classDef gold fill:#D2A24A,stroke:#D2A24A,color:#23241E
  class A,C card
  class B,D gold
```

## 🎙️ The 13 rounds

<p align="center"><img src="assets/rounds.png" alt="The 13 rounds: the goal and you, your users, user flows, edge cases, where it runs, how it looks, behind the scenes, accounts and onboarding, getting it to people, money, production check, my questions for you, how we'll work" width="100%"></p>

Each round asks three to six numbered questions. When you're not sure, it gives you its recommendation and the trade-off, and "your call" is always an answer. If you're not technical, it explains every tech word in plain English as it goes. If you're an engineer, it lets you skip what you already know.

## 🛡️ The 16 production considerations

<p align="center"><img src="assets/checks.png" alt="The 16 production considerations, from security to support and handover" width="100%"></p>

These are the things that separate a demo from an app real people use. Round 11 walks them with you, and [`PLAYBOOK.md`](PLAYBOOK.md) explains each one, with what I learned building Nightcap.

## 🐕 A dry run, start to finish

<p align="center"><img src="assets/run.png" alt="Dry run A: a test agent played a dog walker with 30 clients. 13 rounds, 14 user flows, 12 edge cases, 16 production checks, 7 milestones, and four screens of milestone 1" width="100%"></p>

The kit was tested twice before release, with test agents playing the user:

- 🐶 **Run A, not very techy.** A dog walker in Toronto with about 30 clients wants an app for booking walks and sharing walk photos. The agent explained things in plain words, caught the real problem (double bookings), and wrote a 16-section brief with a 7-milestone plan. Milestone 1 was then built from that brief as a simple web version on made-up data: the screens above, with tests that pass.
- ⚙️ **Run B, an engineer in a hurry.** A Chrome extension and dashboard for code snippets. The agent squashed rounds 1 to 5 into a table of ten defaults, asked five questions with no obvious default, and still wouldn't take "looks good, but…" as a yes.

## 💡 Ideas to try it on

Anything you'd describe to a friend as "I want an app that…" works. A few to get you going:

- 🗓️ A booking app for a small business, like the dog walker's
- 📚 An app just for you that fixes one annoying habit (Nightcap started this way, as a reading app for me)
- 📊 An internal tool to replace the spreadsheet your team keeps fighting with
- 🧩 A browser extension that saves you a few clicks a day
- 🏋️ A sign-up and check-in app for a class, a club or a team
- 🧑‍🏫 A study helper for a course you teach or take
- 🤖 A product that uses AI under the hood (round 7 has questions just for this)
- 🌐 A website or portfolio, when you want it planned properly before it's built

## 🧠 Tips from building Nightcap

From [`PLAYBOOK.md`](PLAYBOOK.md), where each one gets its own story:

1. ⏳ **Spend most of your time on the first prompt.** It gets you about 90% of the way there.
2. 📱 **Decide native or web on day one.** It's the most expensive decision to change later.
3. 🧱 **Let your user flows design the backend.** Write them as "As a user, I should be able to…", with the edge cases, sign-in and onboarding.
4. 🚚 **Decide where it ships before you build.** Keep version 1 small.
5. 👀 **Put it in front of real people,** then work through the sixteen production considerations.

## 📦 What's inside

| File | What it is | Use it if… |
|---|---|---|
| 🧠 `skill/before-you-build/` | The skill, for AI agents that take skills | you use Claude, Claude Code, Codex, Antigravity or another agent with skills |
| 🗜️ `before-you-build-skill.zip` (in `dist/` on GitHub) | The same skill, zipped for uploading | you use claude.ai or the Claude desktop app |
| 📋 `PROMPT.md` | The same interview as one copy-paste prompt | your tool doesn't take skills (ChatGPT, Gemini, an app builder) |
| 📖 `PLAYBOOK.md` | The steps behind it, and the 16 production considerations | you want to understand the why, or plan by hand |
| 📝 `BUILD-BRIEF-TEMPLATE.md` | The brief the interview fills in | you'd rather fill it in yourself |
| 🖼️ `assets/` | The pictures in this README | you want to share how it works |

## 🔧 Install the skill

The skill is a folder called `before-you-build` with a `SKILL.md` file and a `references` folder inside it. Every agent below reads that same folder; only the place you put it changes.

### Claude Code

For all your projects, copy the folder into your personal skills folder:

```bash
mkdir -p ~/.claude/skills && cp -R skill/before-you-build ~/.claude/skills/
```

Or, for one project only, put it in that project's `.claude/skills/` folder:

```bash
mkdir -p .claude/skills && cp -R /path/to/kit/skill/before-you-build .claude/skills/
```

Start a new session, then type `/before-you-build`, or just say "I want to build…" and Claude will pick it up.

### claude.ai and the Claude desktop app

1. Turn on code execution: **Settings → Capabilities** (shown as "Create and edit files" in newer layouts). On Team and Enterprise plans an owner turns this on for the organisation.
2. Go to **Customize → Skills**, click **+**, then **Create skill**, then **Upload a skill**.
3. Choose `before-you-build-skill.zip` (on GitHub it's in `dist/`). Don't unzip it first: Claude wants the zip with the `before-you-build` folder inside.
4. Start a new chat and say "I want to build…", or ask for the before-you-build skill by name.

Skills are available on the Free, Pro, Max, Team and Enterprise plans. The desktop app uses the same account, so a skill you upload on one shows up in the other.

### Codex (OpenAI)

For one project, put the folder in `.agents/skills/` at the root of your repository:

```bash
mkdir -p .agents/skills && cp -R /path/to/kit/skill/before-you-build .agents/skills/
```

For all your projects, use `~/.agents/skills/` instead. Then type `$before-you-build` (or run `/skills` and pick it), or just describe what you want to build.

### Antigravity (Google)

For one workspace, put the folder in `.agents/skills/` at the root of the workspace (the same place as for Codex, so one copy serves both). For all workspaces, use `~/.gemini/config/skills/`. Then type `/before-you-build` in the message box, or just describe what you want to build.

### Any other agent that takes skills

Put the `before-you-build` folder wherever that agent loads skills from. The skill is plain Markdown with the standard `name` and `description` at the top, and nothing to run.

## 📋 No skills? Use the prompt

Open `PROMPT.md`, copy the full prompt into a new chat (ChatGPT, Gemini, Claude, anything) and send it. There's a short version for tools with a small message box.

> 💡 Some app builders start generating code as soon as you send a message. Run the interview in a chat app first, then paste the finished brief and your design screenshots into the builder.

## ❓ Questions

<details>
<summary><b>Does it write any code?</b></summary>

Not until you say "yes, build it". In both dry runs, the project folder held only the brief when the interview ended.
</details>

<details>
<summary><b>I'm not technical at all. Will I keep up?</b></summary>

Yes. It asks how technical you are in round 1 and explains every tech word in plain English. When you're not sure, it recommends an answer and tells you the trade-off. "Your call" is always an answer.
</details>

<details>
<summary><b>I'm an engineer. Do I have to sit through 13 rounds?</b></summary>

No. Tell it you're in a hurry and it squashes the early rounds into a table of defaults for you to correct, and only asks what has no obvious default. It still names the decisions that would be expensive to change later before it lets you skip ahead.
</details>

<details>
<summary><b>How long does it take?</b></summary>

Longer than typing one prompt, on purpose. The interview is the slow part, and it's the part that saves you the most time later.
</details>

<details>
<summary><b>What do I get at the end?</b></summary>

One build brief with 16 sections: the goal, about you, users, user flows, edge cases, platforms, design, architecture, accounts, distribution, money, the production check, what's out of scope, open questions, how you'll work, and a milestone-by-milestone build plan. The template is [`BUILD-BRIEF-TEMPLATE.md`](BUILD-BRIEF-TEMPLATE.md).
</details>

---

<p align="center">
  Made by Amit Maraj (Agentic Amit). Free to use for your own projects. 🌲
</p>
