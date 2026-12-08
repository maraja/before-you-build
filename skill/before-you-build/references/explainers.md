# Plain-language explainers

For the explain lane. Each term has a plain explanation, an analogy where one holds up (and where it breaks, when that matters), and why the person should care. Introduce the idea in plain words first, then the name, then use the name. Keep it to one or two sentences in the conversation; this file has more than you'll need.

## The big pieces

**Frontend and backend.** The frontend is the part people see and tap: the app or the website. The backend is the part that runs on servers somewhere: it stores the data, checks who's allowed to do what, and does the heavy work. *Analogy:* a restaurant's dining room and its kitchen. *Why you care:* most of your decisions about how it looks are frontend; most decisions about cost, security and reliability are backend.

**Database.** Where the app remembers things in an organised way: accounts, saved items, settings. *Analogy:* a set of very strict spreadsheets that many people can use at once.

**Data model (or schema).** The plan for what the database holds and how the pieces connect: a user has many saved items; each item has a title and a status. *Why you care:* you don't have to design it. Give the agent your user flows ("As a user, I should be able to…") and it can work the data model out from them.

**API.** The set of requests the app is allowed to make to the backend: "save this", "give me my items". *Analogy:* a menu. You can order what's on it; you can't walk into the kitchen.

**File storage (blob storage).** Storage built for whole files: PDFs, photos, audio, video. The database keeps a small pointer to each file, not the file itself. *Analogy:* the database is the catalogue; file storage is the shelves. *Why you care:* putting big files in the database makes it slow and expensive.

## How work runs

**Serverless function.** A small piece of backend code that runs only when something calls it, then stops. You pay per invocation, each time it runs. *Analogy (Amit's):* taking the bus. You pay when you ride, and nothing when you don't.

**Always-on server.** A computer in the cloud that runs your backend all day, whether or not anyone's using it. *Analogy (Amit's):* owning your own car. It costs you every month even parked in the driveway, but if you drive all day, every day, it can be cheaper than the bus. *Where the analogy breaks:* a server also gives you more control, for long-running jobs and steady heavy work, not just a different price.

**Event.** Something that happens and should set work off: an upload, a sign-up, a payment, a shared link. Functions are usually triggered by events. *Example (Nightcap):* sharing an article is the event; a function fetches it, pulls out the metadata, cleans it up, runs it through an AI model and stores it.

**Background (asynchronous) work and status.** The app replies straight away, and the slow part finishes later. The database keeps the job's status (waiting, processing, done, failed), so the app can show progress. *Analogy:* ordering at a counter and getting a number. You don't stand at the till while they make it. *Why you care:* nobody stares at a spinner, and a failure can be shown and retried.

**Scheduled job (cron job).** A function that runs on a timer instead of an event: every night, every Monday. *Example:* a weekly email digest.

**Webhook.** Another service calling your backend when something happens on its side, like a payment provider telling you a payment went through.

**Backend-as-a-service.** A provider that gives you the database, sign-in, file storage and functions together, ready to use. Supabase and Firebase are examples. *Why you care:* it's the fastest way to a working backend; the trade-off is less control, and moving away later takes work.

**Cloud provider.** Google Cloud, AWS, Azure: the same building blocks, sold separately, with more control and more setup.

## Where it runs

**Native app.** An app built with the platform's own tools (Swift and SwiftUI for Apple devices, Kotlin for Android). Smoothest feel, every device feature. Costs more per platform.

**Web wrapper (web view).** A website packaged inside an app shell so it can go in the app store. Quick to make, but it often feels wrong: jittery scrolling, controls that don't behave like the phone's own. *Example (Nightcap):* Amit's first version was one of these, and he rebuilt it natively.

**Web app.** Software that runs in the browser. No app store, works on almost any device, fewer device features. A **progressive web app (PWA)** can be added to the home screen and do some things offline.

**Cross-platform framework.** React Native, Flutter and similar: one codebase that becomes both an iPhone and an Android app, with a mostly native feel. A middle path between native and web.

**Share sheet.** The panel that slides up when you tap Share on a phone. Your app can appear in it (through a share extension), so people can send things to your app from anywhere. *Why you care:* knowing the name lets you ask for exactly that.

**Push notification.** A message that appears on the device even when the app is closed. Needs permission from the user.

## Accounts

**Authentication and authorisation.** Authentication is proving who you are (signing in). Authorisation is what you're then allowed to see and do. *Why you care:* most data leaks are authorisation mistakes: someone signed in correctly and could still see someone else's data.

**Magic link.** A one-time sign-in link sent by email. No password to forget.

**Social sign-in (OAuth).** Signing in with an existing account: Sign in with Apple, Sign in with Google.

**Access rules (row-level security).** Rules in the database that only ever return the rows a person is allowed to see, whatever the app asks for.

## Building and shipping

**Code repository (repo) and Git.** Where the code lives, with its full history, so you can see every change and undo one. GitHub is the best-known home for repositories.

**Environment.** A separate copy of the app and backend for a purpose: development (where you build), sometimes staging (a dress rehearsal), and production (what real users use).

**Migration.** A recorded, repeatable change to the database's structure, such as "add a status column". Migrations let you change the database safely and the same way everywhere.

**Deploy.** Putting a new version live.

**TestFlight.** Apple's way of sending test builds of an iPhone, iPad or Mac app to testers before it's on the App Store.

**App Store Connect and its API key.** App Store Connect is Apple's dashboard for your apps. An API key lets tools (including an agent) upload builds and update the listing for you. Treat it like a password.

**Code signing and notarisation.** Apple's way of checking who made an app and that it hasn't been tampered with. A Mac app downloaded from a website needs to be notarised so it opens without warnings.

## Making it production-ready

**Rate limit.** A cap on how often something can happen, such as five sign-in attempts a minute. Stops abuse and runaway bills.

**Safe to retry (idempotent).** Doing it twice has the same effect as doing it once. *Why you care:* when a network drops mid-save, the app can retry without saving two copies.

**Logs and error reporting.** A record of what the app and backend did, and alerts when something breaks. *Why you care:* you hear about problems before your users tell you.

**Backups and restore.** Copies of the database you can go back to. A backup you've never restored is a hope, not a backup.

## AI

**Model.** The AI that does the work (summarising, writing, sorting). Different models trade off quality, speed and price.

**Tokens.** The chunks of text AI providers count and charge by, in and out. Longer inputs and outputs cost more.

**AI step.** One job the AI does inside your product, such as "summarise this article". *Why you care:* each step needs a decision on speed, cost, what happens when it's wrong, and what data it's allowed to see.
