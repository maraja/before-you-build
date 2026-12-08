# [Project name] · Build brief

Version [1] · [date] · Status: [Draft / Approved by (name) on (date)]

How to read the markers:
- **Assumed (recommended):** not decided by me; we went with the recommendation. Change it if it's wrong.
- **Open:** still to decide. The agent asks before it builds anything that depends on it.
- **Not for v1:** deliberately left out of the first version.

This brief covers Amit's Prompt Canvas checklist: about me (2), context (1 and 3), how I work (2 and 15), examples (4 and 7), the template (this page), constraints (2) and references (7).

---

## 1. The goal

- **In one sentence:** [what it does, and for whom]
- **The problem, in my own words:** [told the way you'd tell a friend]
- **Success three months after launch looks like:** [...]
- **Prototype or production:** [a prototype for me / a production app for other people]

## 2. About me and how I work

- **About me:** [who I am, what I care about, anything the product should reflect. For example: "I'm an educator, so bake learning principles into how it explains things."]
- **How I work:** [how often I want updates; what the agent can decide alone; what it must always ask me first]
- **Constraints:** [deadline, budget, tools I must or mustn't use, accounts I already have]

## 3. Who it's for

- **The person (ICP):** [one real person: their job, their day, how comfortable they are with tech]
- **What they do today instead:** [...] and what annoys them about it: [...]
- **When and where they use it:** [...]
- **How many:** [first month] / [after a year]
- **Other roles:** [admin, staff, teachers, ...]

## 4. User flows

Version 1, most important first:

1. As a user, I should be able to [...].
2. As a user, I should be able to [...].
3. As a user, I should be able to [...].

- **The thing people do most:** [...], in [n] taps or fewer.
- **What happens without the user doing anything:** [reminders, digests, background processing, emails]
- **What I (the owner) can do:** [see sign-ups, help with an account, remove content, see usage]
- **Later, not v1:** [...]

## 5. Edge cases

| Situation | What happens |
|---|---|
| First open, nothing in it yet | |
| No internet or a slow connection | |
| Slow work (AI, uploads, imports) | |
| Awkward input (huge file, wrong type, duplicate, broken link) | |
| An outside service is slow, wrong or down | |
| Deleted by mistake | |
| Two devices, time zones, languages | |
| A lot in it (500+ items) | |

## 6. Where it runs

| Platform | Order | Native or web | Why | Trade-off |
|---|---|---|---|---|
| [iPhone] | [1st] | [native] | | |
| [Web] | [2nd] | [web app] | | |

- **Device features it needs:** [share sheet, camera, notifications, offline, widgets, ...]
- **App stores:** [...]
- **One account and the same data everywhere:** [yes / no]

## 7. How it looks

- **References attached:** [file names, and what I like about each one]
- **Brand:** [name, logo, colours, fonts, or "none yet"]
- **Feel, in three words:** [...] · **It should never look like:** [...]
- **Light and dark:** [...]
- **Motion:** [...]
- **Accessibility:** text grows with the system text size; enough contrast in light and dark; labels on every button and image for screen readers; Reduce Motion respected; tap targets at least 44 by 44 points (48 dp on Android).

## 8. Architecture

| Decision | Choice | Why | Trade-off |
|---|---|---|---|
| App or site, per platform | | | |
| Backend | | | |
| Database | | | |
| File storage | | | |
| Background work | [serverless functions, triggered by events / an always-on server] | | |
| Status of slow work | [kept in the database, shown in the app] | | |
| Scheduled jobs | | | |
| AI steps | | | |
| Outside services | | | |
| Prototype or production setup | [shared prototype project / its own production project] | | |

**What's stored, and who can see it** (a plain list, not a schema):
- [Accounts: email, name. Only the person themselves.]
- [...]
- [Files go in file storage; the database keeps a pointer to each one.]

**Events and what happens:**
- [When a user shares a link → a function fetches it, cleans it up, summarises it, stores it, and sets its status to done. The app shows "processing" until then.]

**AI steps** (if any):

| Step | Input | Output | How fast | When it's wrong | Cost cap |
|---|---|---|---|---|---|
| | | | | | |

## 9. Accounts and onboarding

- **Sign-in:** [...]
- **Try before signing up:** [...]
- **The first sixty seconds:** [...]
- **Permissions, and when they're asked for:** [...]
- **Password reset, email change, account deletion:** [...]
- **Teams, roles, invites:** [...]

## 10. Getting it to people

- **Ships first:** [...] · **Then:** [...]
- **Accounts and keys needed, and who holds them:** [Apple Developer Program, App Store Connect API key, Google Play, domain, hosting, backend, AI provider. All in my name.]
- **Testers, and how:** [me, then friends and family on TestFlight or a private link, then ...]
- **Updates:** [...]
- **How people find it:** [...]

## 11. Money

- **Monthly budget while testing:** [...]
- **Costs as it grows:** [hosting, function runs, storage, AI calls, email, store fees]
- **Pricing:** [...]
- **Caps and alerts:** [...]
- **Spend the agent may make without asking:** [nothing]

## 12. Production check

| # | Consideration | Decision for v1 |
|---|---|---|
| 1 | Security | |
| 2 | Privacy and user data | |
| 3 | Accounts, sign-in and recovery | |
| 4 | UX: how people really use it | |
| 5 | Organisation: when there's a lot in it | |
| 6 | Accessibility | |
| 7 | Performance and feel | |
| 8 | Reliability: when things fail | |
| 9 | Offline and sync | |
| 10 | Environments, backups and moving to production | |
| 11 | Logs, errors and knowing what's happening | |
| 12 | Cost and scale | |
| 13 | Testing: look at the screens | |
| 14 | Releases and updates | |
| 15 | Rules, policies and licences | |
| 16 | Support, feedback and handover | |

## 13. Out of scope for version 1

- [...]

## 14. Open questions and assumptions

- **Open:** [...]
- **Assumed (recommended):** [...]

## 15. How we'll work

- **Progress:** [a working build at each milestone, with screenshots of every screen]
- **The agent decides alone:** [...] · **Always ask me about:** [...]
- **Design decisions:** [two or three options / your best one]
- **Made-up data first:** [yes / no]
- **Handoff file:** [yes, updated before every stop]
- **Code lives in:** [...] · **Accounts owned by:** [me]
- **Version 1 is done when:** [every v1 user flow works on the target devices, I've looked at every screen, someone else has tried it, and the production check is done]

## 16. Build plan

| Milestone | What works at the end | How we'll check it |
|---|---|---|
| M1 | The main user flow, end to end, in its thinnest form, on made-up data | |
| M2 | | |
| M3 | | |
| M4 | Ready for testers | |
