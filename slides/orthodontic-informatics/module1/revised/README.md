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
for the organisation's introduction. The selected summary covers the foreword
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
