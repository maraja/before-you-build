# Interview rounds

The question bank for the interview. Each question has up to three parts:

- **The question**, written the way you'd ask it. Reword it to fit the person and their idea; don't read it out like a form.
- *Plain:* one or two sentences for the explain lane (and the guided lane, when the term is new to them).
- *If unsure:* your default recommendation and its trade-off. Use it when they say "not sure" or "your call", and mark it "Assumed (recommended)" in the brief.

Ask three to six questions per message. Skip questions the person has already answered, and confirm them instead ("You said it's iPhone first, so I'll skip that").

Lines marked **Amit** are from his build of Nightcap, as he tells it in "Building a real app". Use them when an example would help; don't overdo it.

---

## Round 1 · The goal and you

*Why this round:* an agent builds better for someone it knows. Amit's planning board starts with "about me".

1. **What are you building, and what problem does it solve?** Tell it the way you'd tell a friend.
2. **Why you, and why now?** What's going on in your life or work that makes you want this?
   **Amit:** "I have historically struggled with reading… I want to just have a really nice reading experience at the end of the night before I go to bed."
3. **Tell me about you.** What you do and what you care about, especially anything the product should reflect.
   **Amit:** "I am an educator", so he asked the agent to bake learning principles into the app.
4. **What does success look like three months after it's live?** You using it every day? A hundred paying customers? A demo for investors? Something your team relies on?
5. **Is this a prototype or a production app?**
   *Plain:* a prototype is for you, or a quick test of an idea. A production app is something other people rely on, with their data in it, so it needs more care (round 11).
   *If unsure:* build a prototype for yourself first, but describe it as if it might grow. **Amit:** Nightcap started as an app for him; friends and family tried it, loved it, and it became a production app.
6. **Any constraints?** A deadline, a budget, tools you must or mustn't use, and accounts you already have (a domain, an Apple developer account, a cloud account).
7. **How do you like to work?** How often do you want updates, what should I decide on my own, and what should I always check with you first?
   *If unsure:* a working update at each milestone; I decide the technical details, and I always ask before anything that costs money, publishes, or changes what users see.

**Fast lane defaults:** production-ready structure at prototype speed · updates per milestone · ask before spending or publishing.

---

## Round 2 · Your users

*Why this round:* who it's for drives everything else: platform, design, sign-in, price. One real person beats a demographic.

1. **Who is it for? Describe one real person who'd use it:** their job, their day, how comfortable they are with tech.
   *Plain:* this is your ICP, your ideal customer profile. A sharp picture of one person beats "everyone".
2. **What do they do today instead?** Another app, a spreadsheet, a group chat, paper, nothing. What annoys them about it?
3. **Where and when will they use it?** On the couch at night, at a desk, one-handed on the go, in a noisy shop, with gloves on?
4. **How many people in the first month, and after a year?**
   *If unsure:* plan for tens in the first month and hundreds after a year. It barely changes the build and keeps the running costs small.
5. **If it's just you at first, who's the second person, and what would they need that you don't?**
6. **Do different kinds of people use it differently?** Customers and staff, students and teachers, members and an admin. Is the admin you?

---

## Round 3 · User flows

*Why this round:* user flows tell the agent exactly what the app does. They're also how the agent designs the database, so you don't have to. Write them the way you'd say them to a person.

1. **Walk me through a normal day with it, start to finish.** What's the very first thing you do?
2. **Now list what a user should be able to do, each as "As a user, I should be able to…".** Aim for five to fifteen.
   **Amit:** "As a user, I should be able to log in and pull up all of my previously saved articles." "As a user, I should be able to open an article, the original source, instead of just a summary."
3. **Which one will people do most, and how many taps should it take?**
   *If unsure:* as few as possible. **Amit:** he wanted sharing an article into Nightcap to take the fewest taps, "because it'll incentivize me to continue sharing."
4. **What has to be in version 1, and what can wait?**
   *If unsure:* version 1 is the main flow, sign-in, and the one or two things that make it worth opening. Everything else goes on a "later" list in the brief.
5. **What should happen without the user doing anything?** Reminders, a daily or weekly summary, processing in the background, emails.
6. **What do you, the owner, need to be able to do?** See who signed up, help someone with their account, remove bad content, see how it's being used.
7. **Does anything involve other people?** Sharing, inviting, comments, teams, roles, payments between people.

Follow up on the main flows: what does the user see straight after each one? A confirmation, a progress state, the result?

---

## Round 4 · Edge cases

*Why this round:* **Amit:** put every edge case you can think of in the first prompt. Things you add later (he added images to the cleaned-up articles after the fact) cost more than things you planned.

1. **What does someone see the first time they open it, with nothing in it yet?**
   *Plain:* that's the empty state, and it's most people's first impression.
   *If unsure:* a short line on what to do first, one button to do it, and an example if that helps.
2. **What if there's no internet, or a slow connection? Does it need to work offline?**
   *If unsure:* show what's already loaded, keep anything the user does in a queue, and say clearly when something is waiting to sync.
3. **Which actions might take more than a second or two?** AI steps, uploads, imports, anything that fetches from elsewhere.
   *If unsure:* reply straight away, do the slow part in the background, and show its status ("processing", then done).
4. **What are the awkward inputs?** A huge file, the wrong file type, the same thing twice, a link that won't load, another language, an emoji in a name.
5. **What if an outside service (an AI model, a payment provider) is slow, wrong or down?**
6. **What if someone deletes something by mistake?**
   *If unsure:* undo for a few seconds, or a confirmation for anything that can't be undone.
7. **Two devices at once? Different time zones? Different languages?**
8. **What does it look like with a lot in it?** Five items is easy; what about five hundred? (Round 11 has more on this.)

---

## Round 5 · Where it runs

*Why this round:* this is the most expensive decision to change later. **Amit:** "When I first came up with it, I was like, I just want an iOS application. Didn't really think about it much." The agent built a website wrapped in an app shell. The scrolling was jittery, it stuttered, and it had none of the native controls he didn't know he wanted yet. When he asked for a native rebuild, the agent pushed back, and it cost more. "If I just told it in the beginning I wanted a native application… it would have built it for me faster and with less tokens."

1. **Where should it run?** iPhone, iPad, Android, a web browser, Mac, Windows, a browser extension, a watch, something else? Which comes first, and which can come later?
   *If unsure:* pick the one place your user will reach for it most (round 2) and make it great there first. Write the others down now anyway, so the backend is planned for them from day one.
2. **Native app or web?**
   *Plain:* there are a few ways onto a phone. A **native app** is built with the phone's own tools (Swift for iPhone, Kotlin for Android); it feels the smoothest and can use every phone feature. A **web wrapper** is a website inside an app shell; it's quicker to make but often feels off (jittery scrolling, controls that don't behave like the phone's). A **web app** runs in the browser; no app store, works everywhere, fewer phone features. **Cross-platform frameworks** (React Native, Flutter) sit in between: one codebase for iPhone and Android with a mostly native feel.
   *If unsure:* if the phone app is the product and people will use it every day, go native on the platform that matters most. If you need everywhere at once on a small budget, or you're testing whether anyone wants it, start with a good web app. Avoid a website in an app shell for anything people use daily. The trade-off: native costs more per platform; web gives up feel and phone features.
3. **Which phone or computer features does it need?** Saving from other apps through the share sheet, the camera, photos, notifications, location, working offline, widgets, haptics, audio with the screen locked, Face ID, files, drag and drop, a menu bar or tray icon.
   *Plain:* each of these is easier, or only possible, in a native app. This list is often what decides question 2.
4. **Will it be in an app store?** Apple's App Store, Google Play, the Mac App Store, the Chrome Web Store.
5. **If it runs in more than one place, should they share one account and the same data?**
   *If unsure:* yes. Plan one backend that every version reads from, and share code between versions where you can.

**Fast lane defaults:** platforms and order · native or web per platform · device features · minimum OS versions · one shared backend.

---

## Round 6 · How it looks

*Why this round:* show it, don't describe it. **Amit:** he copies images of designs he likes onto his planning board and tells the agent, "this is what I would like it to look like."

1. **Can you attach two to five screenshots of apps or sites whose look you love?** Say what you like in each: the type, the spacing, the colours, how calm or busy it is.
   *If unsure where to look:* apps you already use every day, or design galleries such as Mobbin, Dribbble and Godly. Use them for the feel; don't copy anyone's design outright.
2. **Do you have a brand already?** A name, logo, colours, fonts.
3. **Give me three words for how it should feel, and one thing it should never look like.**
4. **Light mode, dark mode, or both?**
   *If unsure:* both, following the device's setting.
5. **Phone first, desktop first, or both equally?**
6. **Any motion or sound?**
   *If unsure:* small, quick motion that shows what just happened, and none when the device's Reduce Motion setting is on.

---

## Round 7 · Behind the scenes

*Why this round:* this is the part non-engineers worry about most and need to know least. **Amit:** you don't need to do data modelling. Give the agent your user flows and it will design the data. What helps is knowing a few words and choosing between a couple of approaches.

1. **What does the app need to remember?** Accounts, saved items, files, settings, history.
   *Plain:* that's your data. I'll turn your user flows into a database design and show it to you as a plain list.
2. **Who can see what?** Only the owner, people they share with, everyone, admins.
3. **Does it handle files?** PDFs, photos, audio, video. Roughly how big?
   *Plain:* big files don't go in the database. They go in **file storage** (often called blob storage), which is built for whole files, and the database keeps a pointer to each one. **Amit:** Nightcap keeps PDFs in blob storage.
4. **Does anything need to happen when something else happens?** A user uploads a file, so it gets processed. A payment comes in, so an email goes out.
   *Plain:* those are **events**. A **serverless function** is a small piece of code that runs only when an event calls it, and costs nothing in between. **Amit:** in Nightcap, sharing an article is the event. A function fetches the page, pulls out the metadata, cleans it up, runs it through an AI model and stores the result.
5. **Serverless functions or an always-on server?**
   *Plain:* **Amit's** analogy: "A function is like using the bus versus a backend server is like owning your own car." You pay for the bus only when you ride it. The car costs you every month, even parked in the driveway ("you're always gonna be paying for this backend server to run, even when no one's using it"), but if you drive all day, every day, it can work out cheaper.
   *If unsure:* functions, for a new product with traffic that comes and goes. Revisit if you get heavy, steady traffic or need jobs that run for a long time.
6. **Does the user need the result that second, or can it finish in the background?**
   *Plain:* if it can wait, the app replies straight away and the work happens **asynchronously** (in the background). The database keeps the job's status, so the app can show "processing" and update when it's done.
   *If unsure:* background, with the status shown. **Amit:** "anytime the function's done running, I don't care when it's done running because I know that I'm going to read my articles later on anyways."
7. **Where should the backend live?**
   *Plain:* a **backend-as-a-service** (Supabase, Firebase and others) gives you a database, sign-in, file storage and functions in one place, quickly. A **cloud provider** (Google Cloud, AWS, Azure) gives you the same pieces separately, with more control and more setup.
   *If unsure:* a backend-as-a-service for a first version. **Amit** uses Supabase for his projects because it's simple and quick to get running (it isn't a sponsor), and says you could build the same thing on Google Cloud or AWS. The trade-off: less control, and moving later is a job of its own.
8. **Prototype setup or production setup?**
   *Plain:* **Amit** runs his prototypes together in one shared project. He says that's fine for prototyping but not for production, and Nightcap has since moved to its own project.
   *If unsure:* if other people's data will be in it, give it its own project and database from the start.
9. **Does anything need to be live, or on a schedule?** Live: chat, editing together, live scores. Scheduled: a daily digest, a weekly email.
   *Plain:* a **scheduled job** is a function that runs on a timer instead of an event. **Amit:** a weekly newsletter could be just one more function, added later.
10. **Any outside services you already use or want?** Payments, email, maps, analytics, a particular API.

### If the product uses AI

11. **Which steps use AI, and what does each one do?** Summarise, sort, pull out details, chat, write, make images, transcribe.
12. **How fast does each need to be? Can it run in the background?**
13. **What happens when the AI gets it wrong?** Can the user see the source, edit the result, or run it again?
    **Amit:** Nightcap summarises, but the user can always open the original source, not just the summary.
14. **Is there anything you can't send to an AI provider?** Private or customer data, health or money details.
15. **What can AI cost per user per month?**
    *If unsure:* run AI steps in background functions, cap spend per user per day, set an alert on total spend, and let me recommend models once the tasks are clear.

**Fast lane defaults:** backend-as-a-service · event-triggered functions · status per job in the database · blob storage for files · own production project · AI in the background with caps.

---

## Round 8 · Accounts and onboarding

*Why this round:* **Amit:** sign-in and onboarding flows belong in the first prompt with everything else. They're the first thing every user touches.

1. **Do people need an account? Could they try it first without one?**
   *If unsure:* let them look around or try a demo, and ask them to sign up when they want to save something.
2. **How should people sign in?**
   *Plain:* options include email and password, a **magic link** (a one-time sign-in link sent by email), Sign in with Apple, Sign in with Google, or a phone number.
   *If unsure:* Sign in with Apple on Apple devices, plus a magic link or Google everywhere. On iPhone, if you offer Google or another social sign-in, Apple generally expects a privacy-friendly option such as Sign in with Apple next to it; check the current App Review Guidelines.
3. **Walk me through the first sixty seconds for a new user.**
   *If unsure:* one screen that says what it's for, sign-in, then straight into doing the main thing once, with an example if it's empty.
4. **Does anything need setting up first?** Permissions, connecting another account, preferences.
   *If unsure:* ask for each permission at the moment it's needed, never all at once on launch.
5. **How do people reset a password, change their email, or delete their account?**
   *Plain:* if an iPhone app lets people create an account, Apple requires a way to delete it from inside the app.
6. **Teams, roles or invites?**

---

## Round 9 · Getting it to people

*Why this round:* **Amit:** "I came up with all of these ideas after the fact." The website and the Mac app each got built separately, one after another, and that cost money, tokens and time. Putting Nightcap on the App Store brought its own setup too: keys and the publishing process. Decide where it ships now, even if you build one place first.

1. **Where does it ship first, and where next?** App Store, Google Play, the web, Mac, Windows, a browser extension.
2. **For Apple's App Store: do you have an Apple Developer account?**
   *Plain:* putting an app on the App Store, or on **TestFlight** (Apple's way of sending test builds to testers before release), needs a paid Apple Developer Program membership. Publishing also needs signing certificates, an App Store Connect listing, screenshots, a privacy policy and Apple's privacy questions. If an agent will upload builds for you, it needs an **App Store Connect API key**, which you create and keep safe.
   *If unsure:* sign up early; approval and setup can take a few days.
3. **Who tests it first, and how?**
   *If unsure:* you, then a handful of friends or family through TestFlight (or a private link for the web), then a wider beta. **Amit:** that's how Nightcap went.
4. **For the web: a domain name? Where will it be hosted?**
   *If unsure:* a host that deploys automatically from your code repository, such as Vercel, Netlify or Cloudflare Pages.
5. **For desktop: Mac, Windows, or both? Inside the app store or a download from your site?**
   *Plain:* a Mac app downloaded from a website needs to be signed and **notarised** by Apple so it opens without scary warnings.
6. **How will people find it?** Your audience, a waitlist, the store listing, word of mouth. Do you need a landing page?
7. **How will updates ship?**
   *If unsure:* automatic deploys for the web, regular store releases for apps, and a backend that keeps older app versions working (round 11, Releases and updates).

---

## Round 10 · Money

1. **What's your monthly budget to run it for the first few months?**
   *If unsure:* aim for close to free while you test. Most backend-as-a-service and hosting providers have free tiers.
2. **What will cost money as it grows?** Let's walk through it: hosting, database, function runs, file storage, AI calls, email, store fees.
   *Plain:* with serverless functions you pay per invocation, each time a function runs. AI calls are often the biggest cost that grows with use.
3. **Will you charge? How?** Free, one-time, subscription, or free with a paid tier.
   *Plain:* digital things sold inside iPhone and Android apps usually have to go through the store's in-app purchase system, and the store takes a commission. The rules differ by country and change, so check the current guidelines.
4. **What should happen if costs spike?**
   *If unsure:* spending caps on AI and other paid APIs, and billing alerts on every account.
5. **How much may I spend on your behalf without asking?**
   *If unsure:* nothing. I'll ask first, every time.

---

## Round 11 · Production check

Walk `production-considerations.md`.

- **Prototype:** a quick pass. Ask the one or two questions per consideration that matter now, and write the rest into the brief as "Not for v1", so they're visible later.
- **Production:** every consideration, with its questions.

Many will already be answered by earlier rounds. Confirm those in a line instead of asking again.

---

## Round 12 · My questions for you

Your own questions, as in step 4 of `SKILL.md`. Typical areas:

- the stack for each platform, and how the platforms share code and data;
- the data you've inferred from the user flows, as a plain list (what's stored, who can see it, where files go);
- which work runs in background functions, which events trigger them, and how status reaches the app;
- outside services, and what happens when each one is down;
- the riskiest technical unknown, and how you'd test it first, before building around it;
- how you'll test it, and on which devices.

Each with your recommendation and a one-line trade-off. Wait for answers.

---

## Round 13 · How we'll work

1. **How do you want to see progress?**
   *If unsure:* a working build at the end of each milestone, with screenshots of every screen.
2. **What can I decide on my own, and what should I always ask about?**
   *If unsure:* I decide implementation details. I ask about anything that changes what users see, costs money, touches user data, or publishes anything.
3. **For design decisions, do you want two or three options to pick from, or my best one?**
4. **Should I start on made-up data, so every screen can be checked without signing in?**
   *If unsure:* yes.
5. **Should I keep a handoff file?**
   *Plain:* a short document of what exists, how it's built, what's been checked and what's next, so any agent or person can pick up where the last one stopped.
   *If unsure:* yes, updated before every stop.
6. **What does "done" mean for version 1?**
   *If unsure:* every version-1 "As a user" flow works on the target devices, you've looked at every screen, someone other than you has tried it, and the production check is done.
7. **Where should the code live, and who owns the accounts?**
   *If unsure:* a private GitHub repository in your name, and every account (store, hosting, backend, domain, AI provider) in your name too.
