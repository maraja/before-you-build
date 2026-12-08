# 16 production considerations

In "Building a real app", Amit promised "at least 14" things to think about before software goes out to real people, from a software engineering point of view. Here are sixteen.

Each one has why it matters, the questions to ask, and a good default to recommend when the person isn't sure. Lines marked **Amit** are from his build of Nightcap.

For a prototype, ask the one or two questions per consideration that matter now and list the rest in the brief as "Not for v1". For a production app, go through all of them. Several will already be answered by earlier rounds; confirm those in a line.

| # | Consideration | In one line |
|---|---|---|
| 1 | Security | Secrets on the server, every access checked on the server |
| 2 | Privacy and user data | Collect less, say what you collect, delete it properly |
| 3 | Accounts, sign-in and recovery | Easy to get in, hard to get locked out |
| 4 | UX: how people really use it | The most common action takes the fewest taps |
| 5 | Organisation: when there's a lot in it | It still works at five hundred items |
| 6 | Accessibility | Bigger text, screen readers, contrast, motion |
| 7 | Performance and feel | Smooth, fast, and fine on an older phone |
| 8 | Reliability: when things fail | Fail visibly, retry safely |
| 9 | Offline and sync | Works in a tunnel, agrees across devices |
| 10 | Environments, backups and moving to production | Prototype setup isn't production setup |
| 11 | Logs, errors and knowing what's happening | You hear about problems before your users tell you |
| 12 | Cost and scale | Know what one user costs, cap what can run away |
| 13 | Testing | Look at the screens, not only the test results |
| 14 | Releases and updates | Old versions keep working, bad releases roll back |
| 15 | Rules, policies and licences | Store rules, privacy law, the rights to what you use |
| 16 | Support, feedback and handover | People can reach you; the next agent can pick it up |

---

## 1. Security

**Why it matters.** Most security problems in AI-built apps are the boring ones: a secret key shipped inside the app, a database anyone can read, a form that trusts whatever it's sent. They're cheap to prevent on day one and painful to fix after someone finds them.

**Ask:**
- Where do the secret keys live? (The answer should be: on the server only. Never in the app, browser code, the code repository, or logs.)
- Is every read and write checked on the server, so a person can only ever see and change their own data, even if they call the backend directly?
- What happens to untrusted input (links, files, pasted text)? Is its type and size checked before it's processed?
- Which actions need a limit, so a bug or a bad actor can't hammer them? Sign-in attempts, uploads, AI calls.
- Who reviews security before launch?

**Good default:** secrets on the server; access rules enforced in the database or backend, not just hidden in the app; input checked on the server; limits on sign-in and expensive actions; dependencies kept up to date; a security review (at least by an agent, with a fresh pair of eyes) before launch.

## 2. Privacy and user data

**Why it matters.** Whatever you collect, you have to protect, explain and be able to delete. Collecting less is the cheapest privacy feature there is. App stores also ask you to declare what you collect.

**Ask:**
- What personal data do you collect, and do you need all of it?
- Which outside companies see it (hosting, analytics, AI providers, email)? Do any of them keep it or train on it?
- Can people export their data and delete their account? Does deleting really delete, files included?
- Where are your users? Some places have privacy laws (the EU's GDPR, for one) that shape what you must do.
- Do you need a privacy policy? (If it's in an app store, yes.)

**Good default:** collect the minimum; a plain-language privacy policy; account deletion that removes files too; AI and analytics providers set not to keep or train on user data, where they allow it.

## 3. Accounts, sign-in and recovery

**Why it matters.** Sign-in is the first thing every user touches and one of the first things to break. Recovery is where people get locked out for good.

**Ask:**
- Which sign-in methods, on which platforms?
- How long do people stay signed in? Can they sign out everywhere?
- What happens when someone loses access to their email or phone?
- Can they delete their account from inside the app?
- What can someone see before they sign in?

**Good default:** use your backend's built-in sign-in rather than building your own password system; Sign in with Apple on Apple devices; a magic link or Google elsewhere; account deletion in the app.

## 4. UX: how people really use it

**Why it matters.** What counts is what someone does on a tired Tuesday, not the demo. **Amit:** "I want to be able to share stuff as quickly as possible… the least number of taps that I have to go through, the better for me, because it'll incentivize me to continue sharing."

**Ask:**
- What's the most common action, and how many taps does it take?
- Is there a designed first-run, empty, loading and error state for every screen?
- Does every action give feedback, so people know it worked?
- Can mistakes be undone?
- Does it follow the platform's habits (the back gesture, the share sheet, keyboard shortcuts on desktop)?

**Good default:** the main action in as few taps as possible; empty, loading and error states for every screen; undo for anything destructive, or a confirmation when undo isn't possible; one obvious main action per screen.

## 5. Organisation: when there's a lot in it

**Why it matters.** Apps feel great with five things in them. **Amit:** "I really am bad when it comes to organization. So all the resources that I share end up in just a pile", with no way to browse by topic. So think about how your user will really end up using it, months in.

**Ask:**
- What does it look like with five hundred items?
- How does someone find one thing again: search, filters, topics, tags, folders?
- Should the app organise things for them (by topic, date or type) so they don't have to?
- What gets old, and what happens to it? Archive, hide, clean up?

**Good default:** search from version 1; automatic grouping where the content allows it; a way to archive; test every list screen with a few hundred made-up items.

## 6. Accessibility

**Why it matters.** Plenty of people use their phone with bigger text, a screen reader, or less motion, and most of us will at some point. It's also far easier to build in than to add later.

**Ask:**
- Does text grow with the system text size (Dynamic Type on iPhone, font scale on Android, browser zoom on the web)?
- Is there enough contrast in light and dark mode, and is colour never the only signal?
- Does every button, icon and image have a label a screen reader (VoiceOver, TalkBack) can read?
- Is the Reduce Motion setting respected?
- Are tap targets big enough? Apple suggests at least 44 by 44 points; Android, 48 by 48 dp.
- On the web, can you do everything with only a keyboard?

**Good default:** all of the above, written into the first prompt, and one pass with the screen reader on before launch.

## 7. Performance and feel

**Why it matters.** People feel slowness and stutter before they can name it. **Amit:** his first version, a website in an app shell, had "very jiggly" scrolling with "a lot of stutters", and as a design and UX person he found it irritating enough to rebuild it natively.

**Ask:**
- How fast should it open?
- Are long lists smooth with hundreds of items?
- Are images sized for the screen they're shown on?
- How does it behave on a slow network and an older phone?
- Is anything loaded that the screen doesn't need?

**Good default:** native, or a well-built web app, for anything used daily; long lists load in pages; images resized when they're uploaded; check on an older device and a slow connection before launch.

## 8. Reliability: when things fail

**Why it matters.** Networks drop, outside services go down, functions time out. A reliable app isn't one that never fails; it fails visibly and recovers. **Amit:** Nightcap keeps each item's status in the database, so the app can show that something is still processing, and the work runs in the background.

**Ask:**
- What does the user see when background work fails?
- Can it retry safely, without creating duplicates (the same thing saved twice)?
- What happens when the AI provider, or any other outside service, is down?
- Does everything that calls out to another service have a timeout?

**Good default:** every background job has a status (waiting, processing, done, failed) that the app shows; retries that are safe to repeat; a "try again" button; a sensible fallback when an outside service is down.

## 9. Offline and sync

**Why it matters.** Phones go into tunnels, planes and bad Wi-Fi. If people use it on more than one device, their changes have to meet up in the middle.

**Ask:**
- Does it need to work offline? For what, exactly?
- What happens to changes made offline?
- If the same thing changes on two devices, which change wins?

**Good default:** what's already loaded can be read offline; changes queue and sync when the connection is back; the latest change wins, unless people edit together, in which case plan for it properly.

## 10. Environments, backups and moving to production

**Why it matters.** The setup that's perfect for a prototype is wrong for production. **Amit:** he runs his prototypes together in one shared project, which he says is fine for prototyping and not the best way of storing data for production; Nightcap has since moved to its own project. Moving later is a job of its own. Deciding now is cheap.

**Ask:**
- Are development and production kept apart?
- How often are backups made, and has anyone ever tested a restore?
- How are changes to the database applied safely (as **migrations**, recorded steps that can be replayed)?
- Can test data ever touch real users' data?

**Good default:** a production project of its own from the first real user; automatic daily backups and one test restore before launch; every database change as a migration; never test against real users' data.

## 11. Logs, errors and knowing what's happening

**Why it matters.** If you can't see a problem, you find out about it from an unhappy user.

**Ask:**
- Will you know when the app crashes or a function fails, before users tell you?
- Where do logs go, and do they leave out secrets and personal data?
- Which few numbers tell you it's working? Sign-ups, the main action per day, failed jobs.
- Does your analytics respect people's privacy?

**Good default:** crash and error reporting in every app; alerts when functions fail; a small dashboard of the few numbers that matter; no secrets or personal data in logs.

## 12. Cost and scale

**Why it matters.** Paying only for what you use is great until something runs in a loop. **Amit's** bus-or-car trade-off is the cost question in one line: functions cost nothing while nobody's using them; a server costs money all the time but can be cheaper under heavy, steady traffic.

**Ask:**
- Roughly what does one active user cost per month? Hosting, function runs, storage, AI.
- What happens at ten times and a hundred times the users? Which part gets expensive first?
- Which caps and alerts are in place?
- At what point would you move from functions to a server, or the other way?

**Good default:** billing alerts on every account; per-user caps on AI and other paid calls; look at the bus-or-car question again when traffic is heavy and steady.

## 13. Testing: look at the screens, not only the test results

**Why it matters.** Automated tests catch broken logic; they don't tell you a screen looks broken. And nothing replaces real people using it. **Amit:** Nightcap went to friends and family on TestFlight before it became a production app.

**Ask:**
- Which flows get automated tests?
- Will someone look at every screen, on every target device and screen size?
- Who tests it besides you, and how do they report problems?

**Good default:** automated tests for the main flows and the backend; screenshots of every screen, on each device size, at each milestone; a small TestFlight or private-link beta before launch.

## 14. Releases and updates

**Why it matters.** Once it's out, every change lands in someone's hands. Store releases take review time, and people don't always update, so old versions of your app keep calling your backend.

**Ask:**
- How do updates ship on each platform?
- Will older app versions keep working when the backend changes?
- Can you roll back a bad release?
- Do you need a way to ask people to update?

**Good default:** only make backend changes that older versions can live with (or version the backend); staged rollouts in the stores; a minimum-version check for the rare breaking change; short release notes.

## 15. Rules, policies and licences

**Why it matters.** App store rules, payment rules, privacy laws and licences can block a launch late, when they're expensive to fix. They're cheap to check early.

**Ask:**
- Have you read the parts of the store guidelines that apply to you (sign-in, payments, user content, AI features)?
- Do you have the rights to the fonts, images, icons and code you use?
- Do you need terms of service?
- If people can post content, how is it reported and moderated?
- Are there rules for your field (health, money, children, education)?

**Good default:** a privacy policy and terms before launch; a licence check on every asset; a report button wherever people can post; professional advice for regulated fields.

## 16. Support, feedback and handover

**Why it matters.** Someone will get stuck. And someone (maybe a new agent next month) will need to understand how it all fits together.

**Ask:**
- How do people reach you?
- When someone writes in, can you see what happened to their account?
- Is there a document of what exists, how it's built, what's been checked and what's next?
- Is everything (code, accounts, keys, domain) owned by you, not by a tool or a freelancer?

**Good default:** a support email and a feedback link in the app; a small admin view; a handoff file kept current; every account in your own name.
