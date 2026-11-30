# Revised M1 comparison deck

This parallel deck implements the [M1 slide plan](../design/D-slides.md). The
[original 26-slide deck](../index.html) remains unchanged for comparison. The course
index and November 30 event page lead to this revised deck and retain labeled
comparison links to the original; earlier event links are unchanged.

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

The final slide loads the course's shared Open-Ortho heading and QR image inside
a local wrapper, which adds the revised closing notes without changing or copying
the shared visible content. The title preserves the original course QR target
using an absolute path so nesting the new deck does not change its destination.

`data-start` records the planned elapsed start as `mm:ss` (or `Pre-start` for the
title); `data-duration` records the duration in seconds. Neither auto-advances
the slides. The notes repeat the planning
allowance. The total is 45 minutes before questions, not a timed rehearsal result.
The detailed data-types slide is omitted from this revised M1 sequence; its
proposed move to M2 is not performed here.

This is a reviewable comparison deck, not a replacement for the original or an
approval of delivery timing. Existing media provenance and the ADA excerpt's
edition/date remain as documented in the plan. No current vendor capability
survey, patient-data upload or live clinical integration is claimed.
