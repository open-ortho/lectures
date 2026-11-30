# Revised M1 comparison deck

This 32-slide deck implements the [M1 slide plan](../design/D-slides.md). Public navigation
links to this version without version labels. The previous 26-slide deck remains
unchanged at its direct URL, without public navigation links.

- [Open the revised deck](index.html).
- [Read the approved M1 message](../design/B-main-messages.md) and
  [argument draft](../design/C-arguments.md).
- Follow the [repository preview instructions](../../../../README.md#editing-and-local-preview).
- Local revised URL:
  `http://127.0.0.1:54385/lectures/slides/orthodontic-informatics/module1/revised/`.
- Local original URL:
  `http://127.0.0.1:54385/lectures/slides/orthodontic-informatics/module1/`.

## Delivery and editing

The opening title can remain visible before the talk starts. Advance once to
begin with “What's wrong with sharing data this way?” The revised slides include
speaker cues in their HTML `<aside class="notes">` elements; press **S** in Reveal
to open presenter view. This is distinct from the earlier
[`PRESENTER-SCRIPT.md`](../PRESENTER-SCRIPT.md), which remains unchanged and does
not govern the revised deck.

### Read-aloud script and stage directions

The embedded notes use a theatrical-script convention adapted for this lecture:

- **SAY:** complete sentences the lecturer can read aloud if the thread is lost.
  Spoken paragraphs remain in delivery order, including recovery transitions.
- *[PAUSE: …]*, *[NEXT FRAGMENT: …]* and *[NEXT SLIDE: …]*: italic, bracketed
  stage directions in a shaded block. Perform
  these silently: pause, invite responses, point to a visual, reveal the next
  fragment or advance to the next slide. **NEXT FRAGMENT** keeps the current
  slide; **NEXT SLIDE** leaves it. Audience responses are not scripted facts.
- *[00:00 · …]*: timing and structural role only, not spoken text.
  The timing remains an allowance, not a command
  to rush the script. The notation is explained here, not repeated on every slide.
- **[REFERENCE]**: a silent, collapsed section containing citations,
  editorial boundaries and preparation material. Expand it for preparation;
  essential spoken explanations and actions are outside it.

Read **SAY** paragraphs in sequence and carry out the intervening directions.
The silent pre-start title has no spoken paragraph; the first spoken words remain
the photograph question on slide 2. Source qualifications needed by the audience
are expressed as spoken sentences, not hidden only in the reference section.
This is a fallback and rehearsal aid, not a requirement to memorize or read every
word. Rehearse the full script and interactions before relying on its planned
duration. All 32 slides use generic `pn-*` classes and the shared
[`presenter-notes.css`](../../../../assets/css/presenter-notes.css), linked inside
each notes block so the stylesheet loads in Reveal's separate presenter window.
CSS generates SAY, action names, reference labels, brackets and italics; the HTML
contains content only. Standard action classes are `pn-pause`, `pn-point`,
`pn-next-fragment`, `pn-next-slide`, `pn-remain-silent` and `pn-questions`;
these label directions but do not execute them. Generated labels are absent from
plain-text exports; the reference summary has an accessible name.
An empty `pn-next-slide` displays **[NEXT SLIDE]**; specific directions remain
where the lecturer needs them. An empty reference summary displays **[REFERENCE]**;
its expandable source notes remain authored content. No vendored notes plugin is
modified.

`index.html` lists the slide order, `slides/*.html` holds slide text and speaker
notes, and `deck.css` contains styles scoped to this comparison deck. The deck
uses the existing course loader, Reveal plugins and night theme. Follow-up
slides reuse subject images as backgrounds at the course's existing 0.2 opacity.
Existing media stays at its original shared path; simple flow and comparison
visuals are HTML rather than duplicate image assets.

Slides 1–24 retain their order. After the shared-exchange design, slides 25–28
ask why vendors lock users in and would adopt open standards, introduce the OECD,
explain restrictive incentives, explain benefits of openness, and address
implementation limits. This is Body synthesis addressing incentives within the
existing three-point argument, not a fourth main point or homework. Review,
conclusion, course handoff and close follow at 29–32 (formerly 25–28).

Slide 25 initially projects only the question. Its notes contain the audience
hand prompt and 60-page tease; one advance reveals the full introduction to the
Organisation for Economic Co-operation and Development as a single fragment on
that same slide. The source is [OECD (2021), *Data portability,
interoperability and digital platform competition*](https://www.oecd.org/content/dam/oecd/en/publications/reports/2021/10/data-portability-interoperability-and-competition_f09a402e/73a083a9-en.pdf),
a 60-page PDF including front matter and references, with [About the OECD](https://www.oecd.org/en/about.html)
for further background. The introduction now gives the OECD's 1961 government
founders, Marshall Plan and Cold War context, purpose and member-government
funding. It also identifies the paper's policy-staff authorship, June 2021
Competition Committee audience and purpose, undisclosed paper-specific funding,
and verified later references in European Commission and UK competition-authority
analysis. These examples establish subsequent use, not a citation count or a claim
of wide citation. Detailed provenance links sit in the internal reference notes.
The selected summary on the following slides covers the foreword
and definitions (p. 3, pp. 10–13), incentives and coordination (p. 14), complementary
services and entry (pp. 20–21), risks (pp. 22–24), and implementation and conclusions
(pp. 45–49). It does not summarize the full paper or establish dental-vendor
findings or any named vendor's intentions; the clinical connection is the
lecturer's application of those mechanisms.

The final slide loads the course's shared Open-Ortho heading and QR image inside
a local wrapper, which adds the revised closing notes without changing or copying
the shared visible content. The title preserves the original course QR target
using an absolute path so nesting the new deck does not change its destination.

`data-start` records the planned elapsed start as `mm:ss` (or `Pre-start` for the
title); `data-duration` records the duration in seconds. Neither auto-advances
the slides. The notes repeat the planning
allowance. The total is 45 minutes before questions, not a timed rehearsal result.
The unchanged budgets for 2–10, 11–14, 15–17 and 18–19 are 9, 9, 7 and 6 minutes.
Slides 20–24 are compressed from 9.5 to 5.5 minutes: feature contrast 1 minute,
each ADA excerpt 1 minute, shared design 1.5 minutes. This makes room for four
minutes on OECD slides 25–28 (75, 60, 60 and 45 seconds), with the question and
introduction sharing 25's 75 seconds. Review still starts at 40:30, and 29–32
retain their 4.5-minute allowance. The compression and the new
segment need checking in delivery; the 45-minute plan is not evidence that these
explanations fit their allowances.
The detailed data-types slide is omitted from this revised M1 sequence; its
proposed move to M2 is not performed here.

This is a reviewable comparison deck, not a replacement for the original or an
approval of delivery timing. Existing media provenance and the ADA excerpt's
edition/date remain as documented in the plan. No current vendor capability
survey, patient-data upload or live clinical integration is claimed.
