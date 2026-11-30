# C - Arguments

Here we expand the main messages into main points and subpoints.

## M1 — argument draft

**Status:** content extraction followed by a proposed argument, for lecturer
review. The slide deck, manifest and embedded presenter notes are unchanged.
This is not a delivery script or an approved new slide order.

The [M1 main message](B-main-messages.md#m1--approved-main-message) is:

> Most dental software solutions unnecessarily impose manual work and restrict
> clinicians’ freedom through vendor lock-in; clinical informatics offers ways to
> reduce these constraints.

### 1. What the existing material says

Numbers below follow the [current M1 manifest](../module1/index.html), including
the title and shared closing. The points summarize visible content and embedded
speaker notes; grouping them here does not change their order in the deck.
Statements about vendors, education or research remain claims made by the
material, not findings established by this extraction.

The separate [companion presenter script](../module1/PRESENTER-SCRIPT.md) is an
earlier proposal. Its explanations of reuse and source context are useful inputs,
but its AI case-presentation hook, message and 60-minute plan are not adopted
here. The selected message above takes precedence; the course target remains
45 minutes plus questions within an hour.

#### Computers are central to clinical work, but ordinary familiarity is not enough

**Sources:** slides 2–6: [most-used tool](../module1/slides/most-used-tool.html),
[patient journey](../module1/slides/why.html), and the
[three](../module1/slides/clinical-informatics-paradox.html)
[paradox](../module1/slides/clinical-informatics-paradox-2.html)
[slides](../module1/slides/clinical-informatics-paradox-3.html).

- Computers appear throughout the patient journey: contact, registration,
  imaging, planning, treatment, appliance production and payment.
- Familiarity with computers in everyday life differs from knowing how to use
  them effectively in clinical work.
- Clinical informatics addresses effective and safe computing in healthcare.
- The slides argue that clinical-informatics education has not kept pace with
  reliance on computers. Their claim about most medical curricula needs evidence.

#### Sophisticated products do not remove the need for basic exchange capabilities

**Sources:** slides 7–11: the ADA-1114 excerpts on
[imaging exchange](../module1/slides/you-ones-asking-this.html),
[conformance](../module1/slides/you-ones-asking-this-2.html) and
[metadata](../module1/slides/you-ones-asking-this-3.html), followed by
[monitoring](../module1/slides/what-problems.html) and
[scanner](../module1/slides/what-problems-2.html) examples.

- The reproduced dental-standard excerpts describe an existing approach to
  viewing, sharing and organizing images: Digital Imaging and Communications in
  Medicine (DICOM).
- They emphasize conformance to specified requirements and metadata—patient,
  examination and image information used to organize, search and retrieve images.
- They mention a Picture Archiving and Communication System (PACS) or a
  DICOM-compliant dental image repository as storage options.
- The product screenshots and notes contrast advanced technology with the
  question, “but what about the basics?” They are illustrations, not a tested
  comparison of current product capabilities.

#### Sharing information can fall back on people rather than connected software

**Sources:** slides 12–19: [sharing prompt](../module1/slides/problem-1.html),
[screen photograph](../module1/slides/sharing-data.html),
[collaborators](../module1/slides/sharing-data-2.html),
[patients](../module1/slides/sharing-data-3.html),
[incompatible systems](../module1/slides/sharing-data-4.html),
[migration](../module1/slides/sharing-data-5.html),
[conversion diagram](../module1/slides/sharing-data-6.html) and
[repeated conversion](../module1/slides/sharing-data-7.html).

- Photographing an image on a screen is a recognizable way people work around
  sharing problems. The notes ask residents how they have seen data shared.
- The collaborator slide identifies extra manual steps, uncontrolled copies,
  privacy exposure and possible patient/recipient mistakes.
- The patient slide raises provision of records to patients; its legal
  predictions and anecdote are not a sound basis for the argument.
- Connecting existing systems and changing systems both require usable transfer.
  The migration slide illustrates re-entry of demographics when transfer fails.
- The conversion slides describe repeated import/export work. The speaker notes
  associate proprietary custom bridges with expense and errors; no measured
  cost or error rate is supplied.

#### Keeping the original records is not the same as keeping the work done on them

**Sources:** slides 20 and 24–25:
[work ownership](../module1/slides/problem-2.html),
[data types](../module1/slides/clinical-data-types.html) and
[interoperability status](../module1/slides/current-interoperability-status.html).

- The deck distinguishes acquired/raw records, derived data and clinical work
  product. The latter includes analytical and manual outputs created by clinicians.
- The notes name selected landmarks, image classifications, clinical entries and
  treatment plans as work that should remain usable when changing tools.
- A PDF, composite image or screenshot may show a result without supplying the
  structured information another tool needs to continue that work.
- The closing content slide asks vendors to provide all these kinds of data in
  reusable forms. Its broad statements about how rarely this happens are not a
  product survey; “ownership” here concerns practical continuity, not legal title.

#### Data trapped in separate systems limits opportunities for AI and research

**Sources:** slides 21–23:
[AI and research](../module1/slides/problem-3.html),
[siloed data](../module1/slides/problem-3-2.html) and
[available technology](../module1/slides/problem-3-3.html).

- Research needs data that can be collected and processed; the notes invite
  residents to consider how they would obtain it.
- The slides identify practice networks and closed software as barriers to reuse.
- AI, large-scale processing, remote computing and networks are presented as
  opportunities to use more of those records.
- The claimed typical sample size and orders-of-magnitude increase are unsupported
  here. The useful point is the obstacle to reuse, not a numerical promise or the
  assumption that more data automatically produces sound research.

#### What the companion proposal adds

The companion's sections on sharing, clinical work and AI/research develop three
useful explanations beyond the brief embedded notes:

- A screen view is not equivalent to a reusable source record with its context.
- Editable measurements and plans need their labels, units and source associations,
  not merely a readable display of the result.
- Manually collecting and explaining records for each AI task can conceal the
  exchange work that software is not doing.

These are explanatory inputs from that proposal, not evidence of a working
integration or measured resident priorities. Its fictional case is unnecessary
to establish the three explanations.

### 2. Proposed main points and subpoints

This is a synthesis of the extracted material around the approved M1 message,
not a claim that the current slides already deliver this argument explicitly.

#### Point 1 — Disconnected tools turn data sharing into repeated manual work

- **With people:** photographing, selecting and resending records adds handling
  steps and opportunities to lose context or select the wrong record.
- **Between systems:** missing usable exchange leads to conversion, custom bridges
  or re-entry; migration exposes the same problem as day-to-day sharing.
- **For AI and research:** someone must first collect and explain the records
  when software cannot make them reusable. A capable model does not supply that
  missing connection.

**Source basis:** slides 12–19 and 21–23; companion explanations above.

#### Point 2 — Freedom to change tools requires taking your clinical work with you

- **Source records are only part of the value:** landmarks, measurements,
  annotations and plans also represent work worth preserving.
- **Readable is not necessarily reusable:** seeing the result in a report does
  not establish that another product can continue the work.
- **Practical independence:** retaining both records and usable work reduces the
  need to repeat an assessment merely because the software changes.

**Source basis:** slides 20 and 24–25; this makes their continuity-of-work
implication explicit without drawing legal ownership conclusions.

#### Point 3 — Clinical informatics offers existing ways out of these constraints

- **The approach already exists:** the DICOM excerpts describe shared requirements
  for imaging exchange rather than a need to invent every connection anew.
- **Preserve useful context:** patient, examination and image information make
  records organizable and retrievable, not merely viewable.
- **Change the expectation:** the closing notes ask for reusable data, including
  clinical work. Advanced product features do not substitute for that capability.

**Source basis:** slides 4–11 and 25. The current deck introduces DICOM but does
not demonstrate a complete standards-based workflow or prove that every work
product can already be transferred. M1 introduces the approach; M2 explains data,
M3 develops the case for open standards and M4 turns knowledge into action.

### 3. Proposed presentation structure

Following the roles explained in the [Doumont guide](doumont.md), the table below
develops an opening and ending around the three points. Wording and placement are
proposals; this is not a slide-by-slide script or a revised manifest.

| Role | Proposed content | Existing material to draw on |
| --- | --- | --- |
| Attention getter | “Computers are everywhere in your practice—so why are we still photographing their screens to share an image?” | Slides 2–3 and 13. A contrast to discuss, not a claim about every resident's practice. |
| Need | Clinicians should be able to reuse records and continue their work across tools; instead, disconnected systems can make people copy, convert and recreate it. | Slides 12–20. |
| Task | Make those avoidable constraints visible and introduce the clinical-informatics approaches that can reduce them. | M1's role in the framework; slides 4–11. This is the lecture's task, not a clinical AI task. |
| Main message | Use the approved M1 sentence quoted above. | Main-messages document. |
| Preview | “We will look at the manual work of sharing data, what happens to the work you create, and the existing foundations for doing better.” | The three proposed main points. |
| Body | Develop points 1–3 above, using the stories, contrasts and explanations in the source material. | Content can be regrouped later; no deck changes are made here. |
| Transition 1 → 2 | “Even if the original image moves, can the work you did on it move too?” | Sharing examples → work ownership. |
| Transition 2 → 3 | “If we need both records and clinical work to remain usable, must every vendor invent a separate solution?” | Work ownership → existing imaging-standard approach. |
| Review | Sharing can impose repeated manual work; keeping source images alone does not preserve clinical work; existing informatics approaches offer alternatives. | Recap the three points, not all slide titles. |
| Conclusion | “These limitations are not simply facts of clinical life: you can recognize them as software requirements that should be addressed.” | The consequence for residents; detailed vendor questions and participation invitations belong in M4. |
| Close | “Your records and your clinical work should remain usable beyond the software you happen to use today.” | Retain the existing Open-Ortho closing; no new activity or homework. |

Slide 1 supplies the course identity and access link; slide 26 is the shared
Open-Ortho closing. They frame the lecture rather than add supporting arguments.

### 4. Evidence boundaries for developing the argument

- The approved message's “most dental software” expresses the lecturer's
  assessment. The examples illustrate mechanisms and experience; they do not
  establish market prevalence.
- The ADA excerpts support an existing imaging approach. Their edition/date and
  current policy status are not established here, and conformance is not proof of
  compatibility for every workflow.
- The migration caption attributes the queue to re-registration during a named
  system change; that cause is not established by the photograph alone.
- Do not build the argument on curriculum prevalence, litigation predictions,
  universal developer behavior, research sample-size claims or the legal music
  analogy. Those are unresolved claims in the existing material, not findings
  endorsed by this draft. The earlier companion lists possible corrections.

The next decision is whether these three points support the intended message
convincingly. Selecting illustrations, revising slides, writing delivery cues
and rehearsing timing are separate later steps.
