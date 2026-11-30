# B — Main messages

This document develops one course-level message and one message for each of the
four modules, using the [course framework](A-five-questions.md). Each module's
message should contribute to the course-level message, not merely name its topic.

**Status:** the lecturer has supplied the course-level intent and module roles.
M1–M3 main messages are lecturer-approved; the course-level and M4 messages
remain candidates. Supporting notes summarize the lecturer's intended meaning.
These decisions do not approve a presenter script, slide revision or activity.

## What counts as a main message

For this document, keep each candidate main message to one concise, memorable
sentence. Put explanations, intended responses and framing in separately labeled
supporting notes, not in the message itself.

The five-message arrangement here—one course message and four module messages—is
our application of message-centered design to this course, not a structure
prescribed by Doumont.

The separate [Doumont guide](doumont.md) explains the broader presentation method
and how we apply it to the course.

## Course-level message

### Candidate main message — for lecturer review

> You do not have to accept today's dental software limitations: the foundations
> for better tools exist, and you can help put them to use.

### Supporting notes — practical meaning

The intended benefits are reduced manual work and the ability to use clinical
data across tools—including AI—rather than keeping it trapped in separate
systems. The candidate's “foundations” refers to established clinical-informatics
frameworks and standards, as described in the course framework.

### Supporting notes — lecturer's intended emphasis

- Convey frustration at being **unnecessarily constrained**, rather than treating
  existing software limitations as unavoidable technical limits.
- Make the missed opportunity tangible: better use of established informatics
  foundations could substantially improve clinical tools and productivity.
- Encourage all three responses: question accepted limitations, articulate better
  requirements and challenge vendors, and recognize and choose better solutions.
- Invite clinicians with something to contribute to participate in standards
  development. Participation should feel approachable, not reserved for software
  engineers or standards specialists.

The intended audience response is: **“We are unnecessarily constrained—and we
can do something about it.”**

The lecturer's vendor experience motivates this position; see the framework's
[account of that experience](A-five-questions.md#the-need-motivating-the-course).
That account is not a market-wide evaluation of every dental software product.
The message should retain its force without presenting such an evaluation as an
established finding.

### Supporting notes — AI's role

AI is the timely hook, not the ultimate purpose of demanding better systems.
AI can make the benefits of connected clinical data easier to see than an
explanation of interoperability alone. It also offers a current reason for
clinicians to demand improvements that were already overdue.

Do not assume residents already understand those benefits. From the lecturer's
recent M3 teaching experience, residents did not fully understand that connecting
AI to data was possible, what it could enable beyond a standalone chat box, or
what making those connections entails. This is the lecturer's audience assessment,
not a formal survey.

The lecturer identified permissions, connectors and integration as practical
challenges of connecting AI to data. How to demonstrate the potential and explain
those challenges remains to be designed; no activity or homework is approved here.

## M1 — approved main message

> Most dental software solutions unnecessarily impose manual work and restrict
> clinicians’ freedom through vendor lock-in; clinical informatics offers ways to
> reduce these constraints.

### Supporting notes

- Use stories and present-day situations to reveal avoidable manual work and
  vendor lock-in, then introduce the available clinical-informatics approaches.
- Make lost independence tangible: can clinicians reuse their records and
  continue their clinical work in another tool?
- M1 establishes awareness and orientation; practical actions come in M4.

## M2 — approved main message

> Knowing how clinical data is created, structured, stored and exchanged helps
> you find, preserve and reuse both acquired records and the clinical work you
> create.

### Supporting notes

- **Value:** understand the value/importance of data: not obvious for everyone.
  that its usable clinical data supports decisions; the software is a means of
  working with it, the software is not what clinicians ultimately need to
  preserve; because you directly pay for the software and not for the data, it
  feels like its the other way around
- **Types:** distinguish acquired/source records from processed outputs such as
  measurements, annotations, analyses and treatment plans. Both matter.
- **Storage:** explain how databases, file systems and network shares relate to
  where records are held and what an application displays. Talk about backups.
- **Transfer:** distinguish people moving files through email, Dropbox or social
  media from systems exchanging usable clinical information. Those services also
  use standard network protocols; M3 explains the clinical standards.

The focus is how data is created, structured and handled—not interpreting its
clinical content or training residents as system administrators.

## M3 — approved main message

> Knowing how clinical data standards work and are developed helps you use
> them—and understand why open standards are the way forward for storing and
> exchanging your data.

### Supporting notes

- Distinguish proprietary formats and connections from shared open standards;
  establish implementing open standards as the sustainable way forward, not
  merely one equally attractive option.
- Teach the relevant standards' names and essential building blocks—enough to
  recognize, request and use them, not become technical experts. E.g. DICOM
  Studies vs Series vs Instance, Accession Numbers, terminology they need to
  know to work with it; terminology that they will be able to re-use for the
  rest of their career
- Explain how standards are developed in M3: they all start from
  clinicians/domain experts. Formal invitation to participate will go in M4, so
  mention it, but no need for details.

## M4 — Candidate main message

> You can gain control over your clinical data one practical step at a time,
> through informed software choices, vendor conversations and existing tools.

### Supporting notes

- **Choose and challenge:** ask vendors to demonstrate export and reuse in
  another tool, not just import and analysis. Ask what happens when you leave.
- **Start small:** use available tools and enable standards-based exchange where
  already supported; begin with a useful, achievable improvement rather than
  replacing the whole clinical system.
- **Retain your own copy:** a clinic-controlled DICOM archive for imaging or a
  FHIR server for supported clinical records can sit alongside vendor software.
  The vendor can keep its own copy and internal representation while the clinic
  retains records accessible through standard formats and interfaces.
- **Make that control real:** check which source records and processed work are
  included, how copies stay current and how another tool can use them. Arrange
  permissions, backups and technical support; residents need not run servers
  themselves. A second server does not automatically supply complete, synchronized
  copies.
- **Participate:** clinicians can contribute needs and use cases to standards
  development; invite those interested to join, without requiring coding skills.

The clinic-controlled server example uses [DICOM storage and retrieval services](https://www.dicomstandard.org/using/dicomweb)
and [FHIR clinical-record storage and exchange](https://hl7.org/fhir/storage.html).
It is an option for building independence, not a claim that every vendor supports
the required exchange or that either standard covers all clinical work.
