# Before you build

**A playbook for building real software with AI, from what I learned building Nightcap**

Amit Maraj · Agentic Amit

---

## Why this exists

AI models are generalists. You can build almost anything with them now, which is why so many people are asking whether SaaS is dead. But the final mile of building real software still takes domain expertise: how do you set up the backend, which technologies do you pick, and which optimisations actually matter? An agent can brute-force its way to an answer, and you pay for that in tokens and in time. You can usually tell, too. It's very easy to tell an AI slop website apart from a rich, hand-crafted one, and the great stuff tends to come from someone who knew the domain, wrote a really good prompt and set up a good harness around the model.

I spent about ten years as a software engineer, including time at Google. When I built Nightcap, I didn't write a single line of the code myself, even though I could have. What I did do was a lot of thinking before the agent built anything, and, honestly, not quite enough of it. A few of the things I skipped cost me money, tokens and time later.

So this playbook is that thinking, written down, including the parts I learned the expensive way, so you can do all of it on day one.

## What Nightcap is

Nightcap is a reading app. I've historically struggled with reading. Good articles pile up during the day, I get overwhelmed, and what I really wanted was a nice reading experience at the end of the night before I go to bed. So during the day I share articles, papers and PDFs into Nightcap from anywhere using the iPhone's share sheet, AI summarises them, and in the evening it puts together what I'm going to read tonight.

It started as an app just for me. Then I tested it with a couple of friends and family, they all said they loved it, and it grew into a production app. It went out on TestFlight first and it's now on the App Store.

## What's in this kit

- **The skill** (`before-you-build`). Install it in Claude, Claude Code, Codex, Antigravity or any agent that takes skills. Before any code gets written, it interviews you in rounds and asks you a lot of questions: the goal, your users, your user flows, edge cases, platforms, design, the backend, AI, sign-in, distribution, cost, and the sixteen production considerations below. It explains everything in plain language if you want it to, recommends an answer when you're not sure, and lets you skip what you already know. Then it writes one build brief, waits for your OK, and only then starts building.
- **The prompt** (`PROMPT.md`). The same interview as one copy-paste prompt, for tools that don't take skills.
- **The brief template** (`BUILD-BRIEF-TEMPLATE.md`). What the interview fills in. You can also fill it in by hand.
- **This playbook.** The steps behind all of it, so you know why it asks what it asks.

The install steps are in `README.md`.

---

## Step 1 · Think before you build

Really think about what you want to build before you actually build it. That sounds obvious, but it's the step almost everyone rushes, me included.

Here's the best way I can explain why it matters: in my experience, a really well-crafted first prompt gets you about 90% of the way there, and everything after it is fine-tuning. So I'd spend about 90% of your time on that first prompt. Every decision you make up front is one the agent doesn't have to guess at, and every guess it gets wrong is something you pay to undo later.

### Get it all in one place

I plan in Prompt Canvas, a free board that runs in the browser. I put everything about the app on one board, export the whole thing as a zip, and hand that zip to Claude, so it gets the words and the pictures in one go. You don't need Prompt Canvas, though. A doc works, or the brief template in this kit. What matters is that everything ends up in one place before you start.

My checklist for that board is: about me, context, how I work, an example, a template, constraints, and references. Here's what goes on it.

**The goal.** What you're building and the problem it solves, in a sentence or two.

**About me.** Tell the agent who you are, because it builds better for someone it knows. I'm an educator, so I asked it to bake learning principles into the app. If you're a nurse, a teacher, a founder or a student, say so, and say what you care about.

**Context.** Write it like you'd speak to a human, not like a spec. Mine was the reading problem above: the overwhelm, the pile, wanting something nice at the end of the night. This is also where you describe who it's for, your user persona or ICP (ideal customer profile). One real person you can picture beats "everyone".

**User flows.** This is the part I'd spend the most time on. Write down everything a user should be able to do, as "As a user, I should be able to…". Two of mine:

> As a user, I should be able to log in and pull up all of my previously saved articles.
>
> As a user, I should be able to open an article, the original source, instead of just a summary.

That second one is a good example of why this matters. Without it, an agent could quite reasonably build an app that only shows summaries. Write down every use case, every edge case, and your sign-in and onboarding flows, because they're the flows every single user goes through.

**References.** Show it, don't describe it. Find designs you like, copy the image onto your board, and say "this is what I would like it to look like." A screenshot says far more than "clean and modern". Use them for the feel, and don't copy anyone's design outright.

**How I work, examples, a template and constraints.** How you want the agent to work with you, an example of what good looks like, the shape you want back, and anything it must or mustn't do (a budget, a deadline, tools you already pay for).

### Put every edge case in the first prompt

In Nightcap, images inside the cleaned-up articles came later, as an add-on. Things you add after the fact always cost more than things you planned for, so get the edge cases in now: what happens when there's nothing in it yet, when the internet drops, when someone shares the same thing twice, when a file is huge.

### Learn the names of things

Knowing a bit of the terminology for how apps are built helps a lot, because you don't have to go back and forth with the agent. I knew that the panel that slides up when you tap Share on an iPhone is called the share sheet, so I could ask for exactly that. You don't need to know all the names. The skill teaches you the ones that come up as you go.

---

## Step 2 · Decide what has to be native, up front

This is the mistake I'd most like you to skip.

When I first came up with Nightcap, I was like, I just want an iOS application. I didn't really think about it much. So the agent built a website and wrapped it in an app shell (a web view). And it was ugly. The scrolling was really jiggly, it had a lot of stutters, and it didn't have the native controls and native UI elements that I really wanted, the ones I didn't know I wanted in the beginning. I'm a big design and UX person, and poor design really irritates me.

So I went back and forth with Claude and asked it to rebuild the app natively, and it gave me some pushback. It was going to take a long time, and it did cost more. If I'd just told it in the beginning that I wanted a native application, which is something you can say in the very first prompt, it would have built it faster and with fewer tokens.

The way I think about it now: native or not is a day-one decision, because it's the most expensive one to change later.

**Ask yourself:**
- Where will people reach for this most: a phone, a laptop, a browser?
- Will people use it every day? If so, how much does a smooth, native feel matter?
- Does it need things only the device does well: the share sheet, the camera, notifications, working offline, widgets, haptics?
- Will it need to be in an app store?

**My rule now:** if the phone app is the product and people use it daily, say "native" in the first prompt. If you're testing an idea or need to be everywhere on a small budget, a good web app is a fine start. Either way, write the choice down.

---

## Step 3 · Design the backend around your user flows

Here's the good news for non-engineers: you don't need to do data modelling. You don't need to know how to design a database. If your user flows are good, the agent can work out the data from them, which is one more reason to spend your time on the flows.

The flows also shape the backend in ways you might not expect. I wanted to share things into Nightcap as quickly as possible, with the fewest taps, because the easier it is, the more I'd keep doing it. That one line decides a lot: the share has to be accepted instantly, and the slow work (fetching, cleaning, summarising) has to happen somewhere else, afterwards. More on that in step 4.

### Ask the agent to ask you

If you're not sure what to build it with, don't guess. Put this in your prompt:

> Ask me any questions that you have about architecture, design, system design, backend choices, technology choices.

It will ask you all of those questions and then give you recommendations. The skill in this kit does exactly that, as round 12 of the interview.

### Prototype setup versus production setup

For a lot of my simple projects I use Supabase (they're not a sponsor; I just like how simple it is). When I'm prototyping, I want to spend as little money as possible, so my prototypes live together in one shared project I use for fun side projects. That's definitely not the best way of storing data, and for a prototype that's absolutely fine. For production it isn't, and Nightcap has since moved to its own project.

So decide early which one you're building. If other people's data will be in it, give it its own project from the start, because moving later is a job of its own.

---

## Step 4 · Use serverless functions for event-driven work

Here's what happens when I share an article to Nightcap. The share is an **event**. It invokes a **serverless function**, a small piece of backend code that only runs when something calls it. The function goes off and scrapes the page, pulls out the metadata, cleans the article up, runs it through an AI model, and stores the result. PDFs and other flat files go into **blob storage**, which is built for whole files, instead of into the database.

All of that runs on a backend-as-a-service, which gives you the database, sign-in, file storage and functions in one place. I use Supabase, but you could build exactly the same thing on Google Cloud or AWS.

### The bus or the car

With a serverless function, you pay per invocation, each time it runs. With a backend server, you're always paying for that server to run, even when no one's using it. The way I think about it, it's almost like taking the bus versus owning your own car. A function is the bus: you pay when you ride, and nothing when you don't. A backend server is owning your car: it costs you every month even when it's parked in the driveway, but if you're driving all day, every day, it can work out cheaper.

So for a new app, with traffic that comes and goes, take the bus. If you end up with lots of steady traffic, a server can be cheaper, and you can move then.

### Reply first, then show the status

Because the work runs asynchronously, the app doesn't wait for it. The share sheet closes, and the status lives in the database, so the app can show that the article is still processing and update when it's done. And honestly, I don't care exactly when the function finishes running, because I know I'm going to read my articles later on anyway.

**Ask yourself:**
- What are the events in your app? Uploads, sign-ups, payments, shared links.
- Which work is slow (AI, imports, big files), and does the user need the result that second?
- What does the user see while it's working, and if it fails?
- How many people will use it, and how steadily? Bus or car?

---

## Step 5 · Plan distribution from day one

Getting Nightcap onto the App Store meant its own setup: keys, and the whole publishing process. Then I wanted it on the web. Then on my Mac. I came up with all of these after the fact, so each one got built separately, one at a time, and that cost money, tokens and time. If I'd written them down on day one, the agent could have planned one backend and shared pieces for all of them from the start.

You don't have to build every platform at once. Just decide where it's going to live, in what order, and put that in the first prompt.

**Ask yourself:**
- Phone, tablet, web, desktop, a browser extension? Which first?
- Is it going in an app store? Do you have the developer account, and do you know who'll hold the keys?
- Who tests it first, and how will they get it?

### Keep it minimal

The nice thing about functions is that new features can be new functions later. A weekly newsletter, for example, could just be one more function on a timer. So keep version 1 small, and keep a "later" list instead of building everything now.

---

## Step 6 · Put it in front of people

When I tested Nightcap with a couple of friends and family, they all said they loved it, and that's what turned it from a prototype into a production app. It went to them on TestFlight, Apple's way of sending test builds before release, and it's now on the App Store. It's become one of the apps I use every day.

That jump from "app for me" to "app other people rely on" is where the next section comes in.

---

## The 16 production considerations

In the video I said there were at least fourteen things to think about before your software goes out to real people. Here are sixteen, from a software engineering point of view: security, UX, accessibility and the rest. Each one has a short why, the questions to ask, and a good default if you're not sure. The skill walks you through all of them, and for a prototype it'll only ask what matters now and park the rest.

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

### 1. Security

Most security problems in AI-built apps are the boring ones: a secret key shipped inside the app, a database anyone can read, a form that trusts whatever it's sent. They're cheap to prevent on day one and painful to fix after someone finds them.

**Ask:** Where do the secret keys live (the answer should be "on the server only", never in the app, browser code, the repository or logs)? Is every read and write checked on the server, so people can only ever see their own data, even if they call the backend directly? Is untrusted input (links, files, pasted text) checked for type and size? Which actions need a limit (sign-in attempts, uploads, AI calls)? Who reviews security before launch?

**Good default:** secrets on the server, access rules enforced in the backend, input checked, limits on sign-in and expensive actions, dependencies kept up to date, and a security review before launch.

### 2. Privacy and user data

Whatever you collect, you have to protect, explain and be able to delete. Collecting less is the cheapest privacy feature there is, and app stores ask you to declare what you collect anyway.

**Ask:** What personal data do you collect, and do you need all of it? Which outside companies see it (hosting, analytics, AI providers, email), and do any keep it or train on it? Can people export their data and delete their account, files included? Where are your users, and do privacy laws there (the EU's GDPR, for one) apply? Do you have a privacy policy?

**Good default:** collect the minimum, write a plain-language privacy policy, make deletion really delete, and set AI and analytics providers not to keep or train on user data where they allow it.

### 3. Accounts, sign-in and recovery

Sign-in is the first thing every user touches and one of the first things to break. Recovery is where people get locked out for good.

**Ask:** Which sign-in methods, on which platforms? How long do people stay signed in? What happens when someone loses access to their email? Can they delete their account inside the app (Apple requires it if your iPhone app lets people create one)? What can someone see before signing in?

**Good default:** your backend's built-in sign-in rather than your own password system, Sign in with Apple on Apple devices, a magic link or Google elsewhere, and account deletion in the app.

### 4. UX: how people really use it

What counts is what someone does on a tired Tuesday, not the demo. For Nightcap, the thing I do most is share, so I wanted it to take as few taps as possible, because that's what keeps me sharing.

**Ask:** What's the most common action, and how many taps does it take? Is there a designed first-run, empty, loading and error state for every screen? Does every action give feedback? Can mistakes be undone? Does it follow the platform's habits (the back gesture, the share sheet, keyboard shortcuts on desktop)?

**Good default:** the main action in the fewest taps, empty, loading and error states everywhere, undo (or a confirmation) for anything destructive, and one obvious main action per screen.

### 5. Organisation: when there's a lot in it

This is my favourite example of thinking about how your user will really end up using the app. I'm really bad when it comes to organisation, so everything I shared into Nightcap ended up in just a pile, with no way to browse by topic. Apps feel great with five things in them. Think about month three.

**Ask:** What does it look like with five hundred items? How does someone find one thing again: search, filters, topics, folders? Should the app organise things for them? What gets old, and what happens to it?

**Good default:** search from version 1, automatic grouping where the content allows it, a way to archive, and every list tested with a few hundred made-up items.

### 6. Accessibility

Plenty of people use their phone with bigger text, a screen reader or less motion, and most of us will at some point. It's far easier to build in than to add later, so put it in the first prompt.

**Ask:** Does text grow with the system text size (Dynamic Type on iPhone)? Is there enough contrast in light and dark mode, and is colour never the only signal? Does every button and image have a label a screen reader (VoiceOver, TalkBack) can read? Is Reduce Motion respected? Are tap targets big enough (Apple suggests at least 44 by 44 points)? On the web, does it all work with only a keyboard?

**Good default:** all of the above in the first prompt, and one pass with the screen reader on before launch.

### 7. Performance and feel

People feel slowness and stutter before they can name it. My web-wrapped first version had jiggly scrolling and stutters, and that, along with the missing native controls, is why I rebuilt it.

**Ask:** How fast should it open? Are long lists smooth with hundreds of items? Are images sized for the screen? How does it behave on a slow network and an older phone?

**Good default:** native (or a well-built web app) for anything used daily, long lists loaded in pages, images resized on upload, and a check on an older device and a slow connection before launch.

### 8. Reliability: when things fail

Networks drop, outside services go down, functions time out. A reliable app isn't one that never fails; it fails visibly and recovers. Nightcap keeps each item's status in the database, so the app can always show where things are.

**Ask:** What does the user see when background work fails? Can it retry safely, without saving the same thing twice? What happens when the AI provider, or any other service, is down? Does everything that calls out have a timeout?

**Good default:** a status for every background job (waiting, processing, done, failed) that the app shows, retries that are safe to repeat, a "try again" button, and a fallback when a service is down.

### 9. Offline and sync

Phones go into tunnels, planes and bad Wi-Fi. If people use your app on more than one device, their changes have to meet up in the middle.

**Ask:** Does it need to work offline, and for what? What happens to changes made offline? If the same thing changes on two devices, which change wins?

**Good default:** anything already loaded can be read offline, changes queue and sync when the connection is back, and the latest change wins unless people edit together.

### 10. Environments, backups and moving to production

The setup that's perfect for a prototype is wrong for production. My shared prototype project was fine for prototyping, but once Nightcap became a production app, it needed a home of its own.

**Ask:** Are development and production kept apart? How often are backups made, and has anyone tested a restore? Are database changes applied as migrations (recorded steps that can be replayed)? Can test data ever touch real users' data?

**Good default:** a production project of its own from the first real user, automatic daily backups with one test restore before launch, every database change as a migration, and no testing on real users' data.

### 11. Logs, errors and knowing what's happening

If you can't see a problem, you find out about it from an unhappy user.

**Ask:** Will you know when the app crashes or a function fails, before users tell you? Do logs leave out secrets and personal data? Which few numbers tell you it's working (sign-ups, the main action per day, failed jobs)? Does your analytics respect people's privacy?

**Good default:** crash and error reporting in every app, alerts when functions fail, a small dashboard of the numbers that matter, and nothing secret or personal in the logs.

### 12. Cost and scale

Paying only for what you use is great until something runs in a loop. The bus-or-car question from step 4 is the cost question in one line.

**Ask:** Roughly what does one active user cost per month (hosting, function runs, storage, AI)? What happens at ten and a hundred times the users, and which part gets expensive first? Which caps and alerts are in place? When would you switch from the bus to the car?

**Good default:** billing alerts on every account, per-user caps on AI and other paid calls, and the bus-or-car question asked again once traffic is heavy and steady.

### 13. Testing: look at the screens, not only the test results

Automated tests catch broken logic; they won't tell you a screen looks broken. And nothing replaces real people using it, which is why Nightcap went to friends and family on TestFlight before it went anywhere else.

**Ask:** Which flows get automated tests? Will someone look at every screen, on every target device and screen size? Who tests it besides you, and how do they tell you about problems?

**Good default:** automated tests for the main flows and the backend, screenshots of every screen on each device size at each milestone, and a small beta before launch.

### 14. Releases and updates

Once it's out, every change lands in someone's hands. Store releases take review time and people don't always update, so old versions of your app keep calling your backend.

**Ask:** How do updates ship on each platform? Will older app versions keep working when the backend changes? Can you roll back a bad release? Do you need a way to ask people to update?

**Good default:** backend changes that older versions can live with, staged rollouts in the stores, a minimum-version check for the rare breaking change, and short release notes.

### 15. Rules, policies and licences

App store rules, payment rules, privacy laws and licences can block a launch late, when they're expensive to fix. They're cheap to check early.

**Ask:** Have you read the parts of the store guidelines that apply to you (sign-in, payments, user content, AI features)? Do you have the rights to the fonts, images, icons and code you use? Do you need terms of service? If people can post content, how is it reported and moderated? Are there rules for your field (health, money, children, education)?

**Good default:** a privacy policy and terms before launch, a licence check on every asset, a report button wherever people can post, and professional advice for regulated fields.

### 16. Support, feedback and handover

Someone will get stuck. And someone, maybe a fresh agent next month, will need to understand how it all fits together.

**Ask:** How do people reach you? When someone writes in, can you see what happened to their account? Is there a short document of what exists, how it's built, what's been checked and what's next? Is everything (code, accounts, keys, domain) owned by you, not by a tool or a freelancer?

**Good default:** a support email and a feedback link in the app, a small admin view, a handoff file kept current, and every account in your own name.

---

## Your first prompt

Once the interview is done, you'll have one build brief. If you're using the skill inside the agent that builds the app, it asks for your OK and then starts building milestone by milestone. If you're building somewhere else, paste the brief into that tool along with your design screenshots, and add this line at the top:

> Don't write any code yet. First, ask me any questions you have about architecture, design, system design, backend choices and technology choices, then give me your recommendations and wait for my answers.

Then answer its questions, and let it build.

## The short version

1. Spend most of your time on the first prompt. It gets you about 90% of the way there.
2. Put it all in one place: goal, about me, context, how you work, examples, constraints, references.
3. Write your user flows as "As a user, I should be able to…", with the edge cases, sign-in and onboarding.
4. Decide native or web on day one.
5. Let your user flows design the backend. Ask the agent to ask you questions.
6. Use functions for event-driven work, keep the status in the database, and remember the bus and the car.
7. Decide where it ships before you build. Keep version 1 small.
8. Put it in front of real people, then work through the sixteen production considerations.

I didn't write a single line of the code for Nightcap, and it's now one of the apps I use every day. Most of that came down to the thinking before the first prompt. So take your time on it.

Amit
