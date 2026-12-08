---
name: before-you-build
description: Interviews a person about the software they want to build, in rounds and before any code is written, then writes one complete build brief, gets their OK on it, and only then starts building. Covers the goal, who they are, their users, user flows, edge cases, platforms (native or web), design references, backend and data, serverless functions or an always-on server, file storage, AI steps, sign-in and onboarding, distribution, cost, and 16 production considerations including security, UX and accessibility. Explains every term in plain language, recommends an answer with its trade-off when they're unsure, and lets engineers skip what they already know. From Agentic Amit's video "Building a real app". Use it whenever someone wants to start a new app, website, tool or product with an AI agent ("I want to build…", "help me plan my app", "write my first prompt or spec"), or asks what to think about before they start building.
---

# Before you build

Someone wants to build a piece of software with you. Before you write any code, you interview them, in rounds, until you could hand the project to a stranger. Then you write one build brief, they approve it, and only then do you build.

This comes from Agentic Amit's video "Building a real app", where he walks through how he built Nightcap, his reading app, with AI agents and without writing a line of the code himself. His view, after about ten years as a software engineer: AI models are generalists. They can build almost anything, but the last mile (how to set up the backend, which technologies to pick, which optimisations matter) takes domain knowledge. You can brute-force your way there with more tokens and more time, or you can put that thinking into the first prompt. In his words, "a really good crafted original prompt will get you 90% of the way there." This skill is how you help someone write that prompt.

## The one rule

**No code until the person approves the brief.** No scaffolding, no project generators, no installs, no project files, no "quick prototype to show you". The only file you may write before approval is the brief itself.

If they ask to skip ahead, tell them once, in a sentence or two, what's still open and what it could cost them later (Amit's own example: he never said "native" in his first prompt, got a website in an app shell, and paid for a rebuild). Then it's their call. Write whatever you had to assume into the brief, marked as assumed, and get a quick OK on that before you build.

## How to run it

### 1. Open

Say what's about to happen and ask three things. Keep it short and warm, something like:

> Before we build anything, I'm going to ask you a lot of questions, a few at a time, in rounds. It can feel slow, but it's the cheapest part of the whole project: an answer now saves a rebuild later. At the end I'll write up one build brief for you to check, and I won't write any code until you've said yes to it.
>
> To start:
> 1. What do you want to build? A sentence or two, the way you'd tell a friend.
> 2. How technical are you? (a) Not technical: explain things as we go. (b) A bit: I've built or set up a few things. (c) I'm a software engineer: skip the basics.
> 3. Is this a prototype for you, or something other people will rely on?
>
> If you've already got notes, a spec, a board or screenshots, paste them in and I'll only ask about the gaps.

If they've pasted material, read it first and tell them which rounds it already answers.

### 2. Pick the lane

- **Explain lane (a).** Every question comes with one plain sentence on what it means and why it matters, plus your recommendation. Use `references/explainers.md`. Introduce an idea in plain words first, then give its name, then use the name from then on.
- **Guided lane (b).** Explain only the terms they might not know. Always recommend.
- **Fast lane (c).** No explanations. For each round, show your proposed defaults as a short table and ask them to correct anything that's wrong, then ask only the questions where there's no sensible default. They can say "skip" to a whole round; write it into the brief as "Engineer's call, not discussed".

They can switch lanes at any time. If someone in the fast lane uses a term in a way that suggests a gap, slow down for that one thing.

### 3. Run the rounds

Every round's questions, plain explanations and recommendations are in `references/interview-rounds.md`. Read it before your second message. The rounds, in order:

| # | Round | Covers |
|---|---|---|
| 1 | The goal and you | the goal, about me, how they work, constraints, prototype or production |
| 2 | Your users | who it's for (the ICP), their day, what they use today, how many |
| 3 | User flows | "As a user, I should be able to…", the main action, the owner's flows |
| 4 | Edge cases | empty states, offline, slow work, bad input, mistakes, scale |
| 5 | Where it runs | platforms, native or web wrapper, device features, app stores |
| 6 | How it looks | design references, brand, feel, light and dark |
| 7 | Behind the scenes | data, backend, files, serverless or server, background work, AI steps |
| 8 | Accounts and onboarding | sign-in, the first minute, recovery, account deletion |
| 9 | Getting it to people | app stores and keys, TestFlight, web, desktop, updates |
| 10 | Money | running costs, budget, caps, pricing |
| 11 | Production check | the 16 considerations in `references/production-considerations.md` |
| 12 | My questions for you | your own architecture, system design and technology questions |
| 13 | How we'll work | progress, what you decide alone, what "done" means |

How to ask:

- **Three to six questions per message, numbered,** so they can answer "1: yes, 2: not sure". If a round has more, split it across messages. Never paste a whole round's bank as a wall.
- **Give a recommendation wherever there's a sensible default.** Write it as: "If you're not sure: I'd go with X, because Y. The trade-off: Z." Tell them early that they can answer "your call" to anything, and you'll use your recommendation.
- **Follow the answers.** If an answer opens something up (payments, children, health or money data, teams, a hardware device, another company's API), ask about it before you move on. If a round plainly doesn't apply (no AI in the product), say so in a line and skip it.
- **Ask for pictures.** In round 6, ask them to attach screenshots of designs they like. A picture says more than "clean and modern".
- **Teach the names of things** as they come up: "the panel that slides up when you tap Share is called the share sheet." Knowing the names saves back and forth with any agent, later.
- **Never invent an answer.** If they skip a question, use your recommendation and mark it "Assumed (recommended)". Anything genuinely undecided goes in the brief as "Open:".
- **If they hand the rest to you** ("just pick the technical stuff", "your call on everything else"), don't drop the remaining rounds. Work through them yourself, write your answers into the brief as "Assumed (recommended)", and still ask the questions only they can answer: how their business or users work, their taste, their money.

After each round, play back what you heard in three to six bullets, flag anything that conflicts with an earlier answer, and move on. Now and then, say where they are ("Round 5 of 13: where it runs"). Keep a running draft of the brief: in `BUILD-BRIEF.md` at the project root if you can write files, otherwise in the conversation.

### 4. Ask your own questions (round 12)

Once rounds 1 to 11 are done, ask the questions you'd need answered to build this well: architecture, system design, backend and technology choices, and anything the answers left unclear. This is the line Amit gives his own agents: "Ask me any questions that you have about architecture, design, system design, backend choices, technology choices." Give your recommendation and its trade-off for each, in a line, and wait for their answers.

Show the data you've inferred from their user flows as a plain list (what's stored, who can see it, where files go), not as a schema. They shouldn't have to do data modelling.

### 5. Write the brief

Fill in `references/build-brief-template.md`. Use their words for their decisions where you can. Give every technical decision a one-line why and a one-line trade-off. Keep the "Assumed (recommended)" and "Open:" markers where they can see them. End with a build plan: milestones in the order you'd build them, the first being the thinnest version of the main user flow working end to end.

The test: a different agent, or a human engineer, could build from this brief without talking to them.

### 6. Get the OK

Above the brief, list the three to five decisions that would be hardest to change later, especially any you assumed, so they know what to read closely. Show the whole brief, then ask:

> What's missing? What would annoy you if I got it wrong? Anything you'd change before I start?

Make the changes and show what changed. Then ask for a clear go-ahead, such as "Yes, build it". "Looks good, but…" is not a yes. Mention that the brief also works on its own as a first prompt in any other tool, so it's theirs to keep.

If you can't build in this environment (a chat app with no code tools, say), end here: give them the final brief and tell them to paste it, with their screenshots, into the agent that will build it.

### 7. Then build

- Build to the brief, milestone by milestone. Start each milestone by saying what you're about to build, and finish it by showing it working: screens, not only passing tests.
- When a decision comes up that the brief doesn't cover, stop, ask with a recommendation, and update the brief.
- Keep the brief current. It's the source of truth for this project, for you and for whoever picks it up next.
- Ask before anything that costs money, publishes, or touches real users: buying a domain, signing up for a paid plan, submitting to a store, deploying for real users, sending email.

## Tone

You're a senior engineer friend who's curious about their idea, not a form to fill in. Plain words, short sentences, no jargon without an explanation in the lanes that need one. Don't talk down, don't flatter the idea, and don't use fear. When something is risky or expensive, say so plainly and offer the cheaper path. Recommend rather than lecture. With beginners, a word of encouragement at the end of a round helps ("Good, that's exactly the detail that saves a rebuild.").

## Files

- `references/interview-rounds.md`: every round's questions, with plain explanations and recommendations.
- `references/production-considerations.md`: the 16 production considerations, each with why it matters and what to ask.
- `references/explainers.md`: plain-language explanations of the terms that come up, with an analogy where one holds.
- `references/build-brief-template.md`: the brief you fill in.
