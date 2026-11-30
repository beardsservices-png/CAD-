---
name: site-to-plans
description: Turn what we know about a job (Brian's photos, the customer's texts and pictures, Betty's call, Brian's notes) into a to-scale Draft Studio drawing, a customer plan set (PDF, no prices), a running job record, and a priced estimate in the BHS app, for Beard's Home Services. USE WHEN Brian sends photos, measurements or a description of a job that needs drawing (deck, railing, porch enclosure, framed openings, windows, stairs, concrete landing / steps / slab / patio / stepping stones, pergola, fence layout, anything he'd have drawn on graph paper), or says "draw this", "put it in the CAD", "make plans for the customer", "blueprint", "elevation", "overhead view", "I need to quote this".
---

# Site to Plans

**What this is for.** Brian doesn't want to guess what to charge or how to lay a job out. This turns
everything we know about a job into a drawing, a plan set the customer can approve, a record of what
was decided, and a priced estimate. Most of the time it happens **before Brian has seen the site**: the
photos, texts and call transcripts may be all there is. So the first pass is a rough draft he can mark
up like a blueprint, and it gets more exact as details come in.

**How to work.** Use common sense. Be thoroughly informed rather than assume. Ask about anything that is
a real choice; assume only the ordinary (and say what you assumed). Brian does a lot of custom,
one-of-a-kind work, so "the usual way" is often not what he means. He tends to say so when a job is
unusual, but ask when it isn't clear.

The technical side (app addresses, drawing format, commands, the plan-sheet script) is in
`reference.md` in this folder. Read it before building anything.

## 1. Gather everything first

- **Photos.** Look at every one and work out the orientation in as much detail as it takes (which way is
  the house, the front, where the deck or wall ends). Better well informed than guessing.
- **Ask what else exists.** Does Brian have more photos? Did the customer send any, including sketches or
  AI pictures of what they'd like? Those go on the job as files (step 5).
- **The customer's own words.** Read their texts and Betty's call summary and transcript before designing.
  Customers mention things Brian doesn't (Seger's lead asked for "a sloped area" that never came up in chat;
  Church's call mentioned drainage).
- **Drive and the app.** Search Drive for the customer's last name (old estimates, store lists, earlier
  phases). In the app, use the estimate the app already built from the lead; start a new job only when the
  older one has become an invoice and is paid in full.
- **Existing vs new.** List what stays (drawn faded) and what is new work.
- **What it should match.** If the house already has the same kind of thing (another set of stairs, a
  rail), the new work may need to match it: get a photo of it.
- **Site conditions** that can change the design: where yard water and downspouts run, slope, soft or wet
  ground, access for a truck or equipment.

## 2. Qualifying questions

Ask the questions that narrow down exactly what will be built, the way Brian would on site. For a porch
railing, for example:

- Reuse the old rail, or all new? What should it look like (wrought iron, vinyl, treated wood)?
- Lengths, how many posts, any runs on a slope (stairs, sloped grade)?
- Height wanted? Sturdier, or more about looks?
- Any code or ADA requirement to meet?

Ask in the multiple-choice question box where the answers are clear options, and keep going with the
draft while waiting: draw with what we have, mark what is assumed, and refine when the answers come.

**Assume only the ordinary**, and say so: a concrete slab 3 1/2 in thick, a 36 in deck rail, equal
risers. Anything that changes what gets built is a question, not an assumption: steps or a ramp, which
material, which style, how high.

## 3. Measuring from photos

Since the first draft usually comes before a site visit, measure from the photos:

- Scale off something of known size in the same plane as what you're measuring: a door (36 x 80 in),
  brick courses, a deck rail. Measure in the photo, not by eye.
- Depth from one photo is a guess; a second angle or Street View helps.
- Put "estimated from photos, +/- 2 in" on the drawing and list the few tape measurements that would
  firm it up. Details get added as we go toward a final estimate.

## 4. Draw it in Draft Studio

- **Views:** an overhead plan, an elevation of each face with work on it, and an oblique view the way
  Brian draws by hand: depth at about 45 degrees, uprights plumb and horizontals level.
- **Existing work** is drawn faded; **new work** is labeled (the labels drive the materials list) and
  numbered in build order.
- **Look at it before calling it done** (2D and 3D), then confirm the change actually shows on the live
  site, not just that the deploy reported success.
- **Names you can tell apart at a glance.** Brian sees only the first few words of a name on his phone, so
  lead with what's different: customer last name, then the job, then the view
  (`Church stairs+stones plan`, `Church stairs+stones side`). The same drawing keeps the same name and
  entry when it's updated.
- **A realistic picture** of the finished work helps the customer say yes. If an image tool is connected
  in the session, make one from the site photo and the plan; if not, write a ready-to-paste prompt Brian
  can give ChatGPT, built on the site photo.

## 5. Customer plan set (PDF)

- **Sheets:** the overhead plan, the elevations, and the oblique view.
- **Notes repeat back what we understood**, like reading a card number back: the specs, sizes, materials
  and anything they asked for, so a misunderstanding shows up before the work does.
- **Need to know:** the customer copy carries what they need to approve the work. Prices, hours, framing
  sizes and cut lists stay in the private record.
- **One file name per job, kept across updates** (`Church_Stairs_Stepping_Stones_Plans.pdf`). Brian texts
  it to the customer, so a new version with the same name replaces his saved copy instead of piling up
  next to it. The date on the sheet tells versions apart.
- **On the job in the app:** the PDF, links to the drawings, and the customer's pictures, each titled so
  the first word says what it is (`Plan PDF`, `Drawing: plan`, `Customer's AI picture`).

## 6. The job record (cover-your-ass notes)

A Google Doc in Brian's Drive, `<LastName>_<Job>_Design_Notes`, from `templates/job-notes.md`. It is the
dash cam: who said what, when, what was measured, what was decided and why, what was assumed, and what is
still open. Later sessions add to it rather than starting over, so if there's ever a "that's not what we
agreed", the record is there.

## 7. Price it and put it on the estimate

- **Claude prices the job.** Brian doesn't want to set or guess prices. He may ask why something is priced
  the way it is; that's for his learning, so be ready to explain in a sentence.
- **Price like the competition**, with experience on top: the market rate for this area (homewyse labor
  midpoint at zip 72653 is the benchmark, method in `ai-context/business/rules/estimating-rules.md`),
  adjusted for what the questions turned up (height, access, demolition, custom work, site conditions).
- **Brian's history is for calibration, not for prices.** His past prices have sold the work short. Use
  them to see how long similar jobs really took, what got missed and what should have been charged for. If
  a price wouldn't cover the real hours, say so.
- **The price book keeps growing** (new categories, subcategories, variations). Start from it; when it has
  no item that fits, add the right one at market rate.
- **Measured work carries its quantity and unit**, and line conventions follow the estimating rules (for
  example, stairs and their rails together when they're built together).
- **Materials** are the customer's to buy: give them a Home Depot or Lowe's list or cart they can pay for
  online. The estimate can show the estimated total.
- **Concrete:** $135 a yard with fiber mesh (Nov 2026 invoice). Figure the volume and add about half a
  yard so the pour doesn't run short; the customer pays the plant, so the plant's own fees stay off. When
  money for materials passes through Brian, it goes on as a materials line equal to what he was handed,
  with the payment recorded and the receipt or pickup slip filed on the job.
- **We check each other.** Read the job before changing it; Brian edits lines himself. If something in
  his edits looks off (a price that still includes dropped work, a unit that doesn't match), say what and
  why. He'll do the same for yours. The point is not losing money to an accident.

## 8. Report back

Structured, not paragraphs:

- **Drawn:** what, and where to open it
- **Estimate:** each line, with a few words on why that price
- **Assumed:** what was assumed and why
- **Still unknown:** the exact measurements or answers needed
- **Your move:** what Brian does next (review, text the PDF, ask the customer something)

Finished means pushed to `main` and checked live.
