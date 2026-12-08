# Before You Build

A free kit for anyone starting a new piece of software with AI, from Agentic Amit's video "Building a real app".

Before any code gets written, it interviews you in rounds and asks you a lot of questions: your goal, your users, your user flows, edge cases, platforms, design, the backend, AI, sign-in, distribution, cost, security, UX, accessibility and more. If you're not technical, it explains everything in plain language and recommends an answer when you're not sure. If you're an engineer, it lets you skip what you already know. Then it writes one complete build brief, asks for your OK, and only then starts building.

## What's inside

| File | What it is | Use it if… |
|---|---|---|
| `skill/before-you-build/` | The skill, for AI agents that take skills | you use Claude, Claude Code, Codex, Antigravity or another agent with skills |
| `before-you-build-skill.zip` (in `dist/` on GitHub) | The same skill, zipped for uploading | you use claude.ai or the Claude desktop app |
| `PROMPT.md` | The same interview as one copy-paste prompt | your tool doesn't take skills (ChatGPT, Gemini, an app builder) |
| `PLAYBOOK.md` | The steps behind it, and the 16 production considerations | you want to understand the why, or plan by hand |
| `BUILD-BRIEF-TEMPLATE.md` | The brief the interview fills in | you'd rather fill it in yourself |

## Install the skill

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

## No skills? Use the prompt

Open `PROMPT.md`, copy the full prompt into a new chat (ChatGPT, Gemini, Claude, anything) and send it. There's a short version for tools with a small message box.

A tip: some app builders start generating code as soon as you send a message. Run the interview in a chat app first, then paste the finished brief and your design screenshots into the builder.

## How it goes

1. It asks what you want to build, how technical you are, and whether it's a prototype or for other people.
2. It interviews you in thirteen rounds, three to six numbered questions at a time. Answer "your call" to anything and it uses its recommendation.
3. It asks its own questions about architecture, system design and technology, with recommendations.
4. It writes one build brief and asks what's missing.
5. It builds only after you say "Yes, build it".

Set aside some time. The interview is the slow part on purpose: in Amit's experience, a really well-crafted first prompt gets you about 90% of the way there.

---

Made by Amit Maraj (Agentic Amit). Free to use for your own projects.
