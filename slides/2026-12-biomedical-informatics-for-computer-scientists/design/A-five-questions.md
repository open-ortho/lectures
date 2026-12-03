# A — Lecture framework

**Status: planning inputs confirmed with the lecturer; the main message is approved
in [B](B-main-messages.md#approved-main-message), with the implemented argument and
slide sequence recorded in C and D.** This brief records the purpose, audience,
content, time and setting of *Biomedical Informatics for Computer Scientists*.
It does not approve an argument outline, slide sequence or deck revision.

## Why — purpose

When I go to dental conventions, I always walk the exhibition hall and speak
with vendors. Even in 2026, my experience is that almost all the vendors I speak
with are unfamiliar with clinical informatics, let alone HL7, SNOMED or DICOM.
Some developers do implement DICOM, but see it only as a compliance requirement
or a format for radiographs and 3D imaging, rather than infrastructure they can
build on.

I see software being built with no open-standards-based interoperability at all.
Some software that claims to support DICOM extracts the pixel data but discards
the clinical metadata, then asks the user to re-enter information already in the
DICOM header. Examples include cephalometric tracing software that imports a
DICOM radiograph but still requires the user to calibrate it manually against a
ruler in the image, even when appropriate pixel-spacing metadata is available.
Other software requires the user to select the patient manually without using
the patient-identification metadata to help associate the image with the right
record.

I also encounter companies designing their own public APIs from scratch rather
than investigating FHIR or existing FHIR implementations—not as a deliberate
strategy, but because they do not know those resources exist. These observations
explain my motivation for the lecture; they are not a systematic survey of vendors.

This has to change. Software developers must learn during their education that
clinical informatics exists, so they can steer the organizations they eventually
join toward informed use of existing standards and resources.

This lecture aims to help computer science students recognize existing
healthcare infrastructure and communities, and investigate existing work before
reinventing solutions. It gives students starting points for further learning,
development and research.

Students must also recognize the responsibility that comes with this work:
clinical software can affect people's health and lives. The lecturer has personally
encountered developers delivering subpar code, including incorrect patient
identifiers, while not taking that responsibility seriously. This is attributed
firsthand experience, not a measured frequency or a documented injury case.
The invitation to join the field is conditional on taking patient safety seriously.

The lecturer's particular perspective is: **what makes clinical informatics
different, and what is cool and fun about it?** Show both substantial foundations
to build on and important problems still worth improving. This is an informative
orientation, not a compressed implementation course or the persuasive argument
used for orthodontic residents in M1.

## Who — audience

A mixed computer science audience; the balance of undergraduate and graduate
students and their experience are unknown. This is the lecturer's first session
with this audience. Faculty may also attend. No medical background is required.

Connect the material to computing ideas while explaining healthcare context and
unfamiliar specialist terms. Do not equate uncertain seniority with an absence of
computing knowledge, or assume expertise in a particular framework.

## What — content

The following categories define scope, **not delivery order**. Existing slides
are starting material, not a fixed sequence or a requirement to retain every detail.

### Safety-critical responsibility

Give this subject a dedicated slide: poor medical software has caused human harm.
Use the documented Therac-25 radiation-overdose accidents as historical evidence,
and the lecturer's patient-identifier experience as a separate warning about
engineering responsibility. Compare the stakes with safety-critical work in
military systems, aeronautics and aerospace, without claiming identical hazards
or regulation. Preserve the lecturer's direct warning: if someone is unwilling
to take those stakes seriously, they should choose another domain.
Explain that safety depends on system design, safeguards, validation and responses
to failures—not good intentions or code quality alone.

### Established standards and a mature ecosystem

Show that healthcare standards exist and are used. Decades of work have produced
specifications, software, libraries, servers, viewers, test tools and communities.
Give students useful entry points: reuse existing foundations rather than rebuild
what is already available.

### A variety of standardization approaches

Use DICOM, HL7 v2, FHIR and openEHR to illustrate different approaches, rather than
presenting an acronym catalogue. Having a clinical information model is not what
distinguishes openEHR: other standards have information models too.

Emphasize openEHR's target: the **persistent clinical record's logical structure**,
with tools for building repositories and applications from clinical objects.
Contrast that with exposing a conformant exchange interface over a differently
organized internal database. Preserve the lecturer's interest in the modeling,
template and query tooling. Do not imply that different openEHR implementations
must use identical physical tables, indexes or database engines.

### Standards flexibility and changing clinical knowledge

Explain how medical software standards come from medical domain knowledge,
doctors, who write down their needs in plain english, in use cases and
functional requirements, which domain level associations (like the ADA) publish
as standards. These can then be used to make the standards and the
implementation guides.

Explain why a vast domain spanning specialties, workflows and jurisdictions
needs extensible representations, and why new discoveries and changing practice
require continued amendments and adaptation in standards and how constantly and
relatively easy and accepted it is to make these changes (e.g. DICOM CPs,
multi-year releases).

### Deliberately scoped implementation

Make explicit that a single application is generally not expected to implement
an entire broad healthcare standard. Select the capabilities needed for the
application's role and implement their applicable requirements correctly. Explain
profiles, capability declarations or conformance statements as ways to describe
scope—not excuses for ignoring requirements. Frameworks can likewise grow
modularly, resource by resource or service by service.

Contrast this with a general UTF-8 decoder: handle valid 1–4-byte sequences,
check continuation bytes and ranges, and detect invalid or truncated input.
All decoding requirements apply; selecting healthcare capabilities is not the
same as omitting required decoding behavior. This is not a claim about implementing
every Unicode text-processing feature or about other domains never evolving.

### Useful applications on shared infrastructure

Show appealing, concrete application capabilities built on existing infrastructure.
Begin with a deliberately simplified network: an image server and a clinical-data
server with applications using their services. This is a teaching model, not a
universal deployment requirement. Make the possibilities understandable before
introducing the additional infrastructure needed in real deployments.

### Unanswered questions and non-ideal solutions

After showing useful applications, expose the complications: patient identifiers
across systems and differing clinical terms and representations. Introduce patient
identity cross-reference managers (PIX managers) and terminology services as
existing approaches to those distinct reconciliation problems.

Show what the approaches accomplish, what makes them cumbersome or imperfect,
and where improvement could be investigated. Complexity alone is not evidence
that a research problem is unsolved. The intended discovery is that **the field
is not all solved**, not that existing work should be discarded.

### Stability and backward compatibility

Explain why improving models and interfaces is difficult when deployed systems
and historical records must remain usable. Relate compatibility constraints to
the problems above rather than giving an isolated technology chronology.

### Collaboration, humanitarian purpose and enjoyment

Convey the lecturer's experience of people working together across organizations
and countries to help others through healthcare. Use Connectathons to show the
fun, technically enthusiastic side of joint implementation and interoperability
testing—not merely a compliance process.

The lecturer's ISS/Antarctica analogy expresses a shared-purpose atmosphere; it
is not a factual claim that healthcare has no borders, commercial interests or
institutional barriers. Connect the collaboration to opportunities for students
to join existing work and contribute improvements. Specific participation routes
and any claims about particular events need checking during content development.

## When — time

The delivery goal is a one-hour lecture, not a rehearsed timing result. The
scheduled date and interval are maintained in the [event guide](../../../events/2026-12-02-biomedical-informatics/README.md#event),
which records December 2, 2026 and a 15:10–16:25 Eastern slot. No additional agenda
is inferred from the difference between the slot and the lecture target.

## Where — setting

The same [event guide](../../../events/2026-12-02-biomedical-informatics/README.md#event)
records White 411, Case Western Reserve University. Room equipment and presentation
setup have not been established in this brief. Keep logistics authoritative in
the event record rather than maintaining a second schedule here.

## Design boundary

[B](B-main-messages.md) records the approved message; [C](C-arguments.md) captures the
explanatory argument. [D](D-slides.md) records the implemented slide plan and script.
Georgia Tech CS 6440 and the earlier
comparison are reference material, not a requirement to copy a semester syllabus.
The lecturer-selected scope above supersedes the earlier proposed topic catalogue.
Source and media checks are recorded alongside the implemented examples in D and
the slide references; future revisions need the same checks before projection.
