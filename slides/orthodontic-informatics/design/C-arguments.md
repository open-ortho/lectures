# C - Arguments

Here we expand the main messages into main points and subpoints.

## M1 — argument draft

**Status:** source extraction followed by a revised argument and presentation
structure, for lecturer review. The screen photograph opens the proposed lecture;
three brief needs lead into the paradox and the lecturer's origin story, then the
task, main message and preview. The body develops those needs rather than listing
them again. The slide decks, manifests and presenter script are unchanged; slide
moves described below have not been applied.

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

**What “companion proposal” means:** the separate Markdown document
[`module1/PRESENTER-SCRIPT.md`](../module1/PRESENTER-SCRIPT.md), titled “M1 companion
presenter script — proposed AI frame.” It is an earlier assistant-drafted attempt
to add an AI framing and slide-by-slide speaking cues to the existing M1 deck
without changing its order. It is not the embedded HTML speaker notes and is not
automatically loaded in Reveal's presenter view.

This argument draft borrows useful explanations of reuse and source context from
that earlier script, not its AI case-presentation hook, proposed main message or
60-minute plan. The approved M1 message above and the structure proposed below
take precedence for the present design; the course target remains 45 minutes
plus questions within an hour. The older script has not yet been reconciled with
these decisions.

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

#### Historical material for the lecturer's origin story

The [2023 lecture](../../2023-orthostudents/index.html) includes a “Why am I here?
What are my objectives?” section naming Alex Moullas. Its notes trace the course's
origin to a conversation with an orthodontic student and describe making
unrecognized problems visible so clinicians can help address them.

The lecturer now recalls Alex asking him to develop the “perfect software.” That
detail comes from the lecturer's account, not the historical slide text. The
section's [existing image](../../../assets/img/moullas.jpg) is a portrait, not a
photograph of a lecture; a different image from that occasion has not been located.
The section is not in the current M1 manifest.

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

The body now follows the lecturer's three problem areas: **sharing data, retaining
clinical work, and research/AI reuse**. These replace the previous grouping in
which “existing ways out” was the third point. Existing informatics approaches
answer all three needs and receive a brief synthesis after the body.

#### Need versus body: the same subjects, different jobs

Doumont defines the need as the gap between actual and desired situations; the
body supports the main message. The opening can therefore name these three gaps
without spending the stories and explanations that develop them later.

| Need: what clinicians should be able to do | Present obstacle, stated briefly | Body: what the audience will understand |
| --- | --- | --- |
| Share data with people and systems. | People copy, resend, convert or re-enter information when usable exchange is missing. | Why passing along a screen view is not the same as exchanging a reusable record, and how software can remove handling steps. |
| Keep and continue their clinical work. | Exporting original images or a final report may leave measurements, annotations and plans trapped in the product. | How software dependence persists even after a nominal export, and what continuity of work requires. |
| Use records for research and AI. | Relevant data remains scattered or inaccessible, requiring manual collection and reconciliation. | Why useful reuse depends on accessible records with context, not simply on a capable model or more computing power. |

The need can occupy three short problem slides, one per row, or a single overview
if time is tight. Save detailed examples, mechanisms and possible alternatives
for the body. This is deliberate development, not a second delivery of the same
problem list: **the need establishes why to care; the body explains the problem
and supports the proposed way forward.**

#### Point 1 — Disconnected tools turn data sharing into repeated manual work

- **Story:** return to the opening photograph and develop residents' answers
  through the collaborator example: selecting, photographing and resending records
  adds steps and opportunities to lose context or select the wrong record.
- **Mechanism:** the photograph conveys a view, not necessarily the source record
  and its patient/examination information. Missing usable exchange also leads to
  conversion, custom bridges or re-entry between products.
- **Second illustration:** use migration or the conversion diagram to show the
  same dependence between systems, without narrating every sharing slide.
- **Way forward, introduced briefly:** the DICOM excerpts supply an imaging
  example of shared exchange requirements and retained metadata. They do not
  establish that a particular product implements the required workflow.

**Source basis:** slides 7–9 and 12–19; companion explanations above.

#### Point 2 — Freedom to change tools requires taking your clinical work with you

- **Story:** the original image can leave a product, but can the selected
  landmarks, measurements and plan leave in a form another tool can continue?
- **Mechanism:** a readable PDF or screenshot of a result need not preserve the
  editable information and source links behind it.
- **Practical independence:** access to both records and usable clinical work
  reduces dependence on the product in which the work was created.
- **Brief oral distinction:** “The image you acquired and the measurements or
  plan you created are both information worth retaining.” Do not turn this into
  the full data-types lesson; that belongs in M2.

**Source basis:** slides 20 and 24–25 and the companion's data-types explanation.
“Work ownership” means practical continuity here, not a legal ownership claim.

#### Point 3 — Research and useful AI need reusable records, not just more computing power

- **Story/question:** use the existing research prompt: how would you obtain the
  relevant records from the systems holding them?
- **Mechanism:** when records cannot be retrieved with their context, someone
  must collect and reconcile them before use. More capable AI does not make that
  missing access or clinical context appear.
- **Opportunity:** connected, interpretable records make further uses possible;
  collection alone does not establish permission, suitability or reliable output.
- **Way forward, introduced briefly:** reusable records and shared exchange
  requirements address part of this obstacle. M3 develops the standards, not M1.

**Source basis:** slides 21–23; companion explanations above. No sample-size
promise or new case-presentation exercise is needed.

**Synthesis across the three points:** reuse depends on usable information and
exchange capabilities, not only impressive product features. Clinical informatics
offers existing approaches; the ADA/DICOM material introduces one, not a complete
solution for every type of clinical work. This leads into the review and the
M2–M4 course handoff rather than adding a fourth main point.

### 3. Proposed presentation structure

Follow the sequence in the [Doumont guide](doumont.md): **Attention getter → Need
→ Task → Main message → Preview → Body with transitions → Review → Conclusion
→ Close**. The paradox and Alex story are bridges from the stated needs to the
task, not extra main points before the preview. Their placement is our course
design, not an additional rule attributed to Doumont.

The first spoken words accompany the screen photograph. Keep its existing
question exactly; do not precede it with the former computers-everywhere setup.

| Role | Proposed content | Existing material to draw on |
| --- | --- | --- |
| Attention getter | Show the screen photograph: **“What's wrong with sharing data this way?”** Take a few observations without delivering the full sharing explanation. | Current slide 13, `sharing-data.html`. It introduces the first problem directly. |
| Need | Briefly establish the three gaps above: sharing data, retaining clinical work and using records for research/AI. | Current problem slides 12, 20 and 21, condensed rather than followed by all their stories here. |
| Need → Task bridge | Use the clinical-informatics paradox now: everyday computer familiarity is not preparation for clinical computing. Ask about residents' own training rather than asserting how common a curriculum gap is. Then tell the Alex Moullas story: he asked for the “perfect software.” | Current slides 2–6; historical “Why am I here?” section and lecturer's account. This explains the speaker's involvement after the audience has a reason to care. |
| Task | “My task in this lecture is to help you recognize these constraints and introduce the clinical-informatics approaches for reducing them.” The Alex story leads into this present task; building perfect software is the story's request, not what the lecture promises. | M1's agreed awareness/orientation role. Keep the personal story brief rather than making it a biography. |
| Main message | Use the approved M1 sentence quoted above. | Main-messages document. |
| Preview | “We will examine what gets in the way of sharing records, keeping your clinical work and reusing data for research and AI—and how clinical informatics can help.” | Announces the three body points, not another problem exposition. |
| Body | Develop the three points through stories, mechanisms and brief introductions to alternatives; finish with the synthesis above. | Revisit the opening photograph to explain it, rather than repeating the opening question as a new hook. |
| Transition 1 → 2 | “Even if the original image moves, can the work you did on it move too?” | Sharing examples → work ownership. |
| Transition 2 → 3 | “If records and clinical work are difficult to reuse for one patient, what happens when you want to use them across patients for research or AI?” | Continuity of clinical work → secondary reuse. |
| Review | Sharing requires more than passing along a view; changing tools requires usable clinical work; research and AI require accessible records with context. Clinical informatics offers approaches to reducing these constraints. | Recap the body and its synthesis, not every example. |
| Conclusion | “You do not have to treat these limitations as inevitable: they are requirements our software should address, and you can learn to recognize the alternatives.” | Audience consequence; M2 explains data, M3 establishes the open-standards route, M4 develops action. |
| Close | “Your records and your clinical work should remain usable beyond the software you happen to use today.” | Retain the existing Open-Ortho closing; no new activity or homework. |

The current title/access slide can remain visible before the spoken opening; it
need not delay the first question. All source slide numbers here refer to the
unchanged manifest, not the proposed new order.

### 4. Slide placement and the brief M1 data-types explanation

These are proposed deck changes recorded here, **not applied**:

- **Opening:** make the screen-photograph slide the first spoken moment, with its
  question unchanged. Use a brief problem overview next, not the full body.
- **Paradox:** place it after the three needs, as the bridge toward the lecture's
  task. The most-used-tool and patient-journey material can support that contrast;
  it does not all need separate treatment before the body.
- **Alex story:** the historical slide is available for adaptation. Its existing
  portrait can accompany the story, but it is not the lecture photograph recalled
  by the lecturer. Do not imply this material has already been restored to M1.
- **Clinical Data Types:** remove the dedicated slide from M1's eventual sequence
  and place it with M2's data fundamentals, before storage/interfaces. The
  [current M2 manifest](../module2/index.html) has no dedicated data-types slide;
  the [approved M2 scope](B-main-messages.md#m2--approved-main-message) already
  includes source records and processed work. M2 needs the detailed treatment.
- **Keep the script material:** the companion's “Clinical Data Types” section
  remains available, unchanged. In the proposed M1 delivery, use only the brief
  source-record/clinical-work distinction under point 2 if needed; omit the
  separate taxonomy explanation when time is tight. No four-minute block is
  carried over from the older script, and its legal music analogy is not adopted.

This pass revises only this argument document. Actual slide moves, a revised
manifest and reconciliation of the older presenter script are separate edits.

### 5. Evidence boundaries for developing the argument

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

The next decision is whether the brief need overview, lecturer's task and three
developed body points make a convincing progression without a repetitive opening.
The structure must still fit 45 minutes plus questions; no timed rehearsal or
deck revision is claimed here.
