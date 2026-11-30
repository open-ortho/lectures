# A — Course framework

**Status: lecturer-approved framework.** This document records the agreed
purpose, audience, content scope, timing and setting for the four-module course.
It does not approve a main message, argument structure, presenter script or slide
revision. Message selection is the next design stage, B.

The five questions follow Jean-luc Doumont's presentation-planning summary:
**Why? Who? What? When? Where?** See his
[Effective oral presentations](https://principiae.be/pdfs/TM&Th-3.0-summary.pdf).
The answers below are the lecturer's course-design decisions and audience account,
not findings established by that source.

## Why — purpose

After the course, residents should:

- Recognize clinical/biomedical informatics as an established field that provides
  frameworks for clinical infrastructure, developed with clinicians' contributions.
- Understand what functionality they can reasonably expect from clinical systems
  and ask for it confidently, both during training and later in practice.
- Make an informed choice about whether to demand improvements or accept existing
  arrangements, rather than accepting them because they do not know alternatives
  exist.

The course is intended to raise informed demand for useful functionality, not to
turn residents into software engineers or make them responsible for implementing
institutional infrastructure.

### The need motivating the course

Residents may encounter fragmented clinical tools and repeated manual transfer of
records without a clear model of how well-connected clinical systems could work.
The educational gap is not only operating software: it is recognizing better
possibilities and expressing clinical requirements with confidence.

The lecturer also wants to address software vendors' lack of awareness or
implementation of clinical-informatics frameworks. He has repeatedly visited
dental trade shows, both in Italy and in the US, and has spoken and interviewed
vendors since about 2005: his findings are that there are no vendor whatsoever
that has an actual informed idea of the clinical informatics resources available
to them. The few that know something, have some scattered knowledge of DICOM,
whatever minimum necessary to implement it. He has seen cephalometric software
that "supports" DICOM: it loads the DICOM pixeldata, completely ignores all the
metadata, and asks the user to manually register/calibrate the cephalogram using
the ruler in the patient space and mouse, even though that same
calibration/scale data was right there, a lot more accurate, in the DICOM
attributes. Similar software igonre the patient data, forcing the user to
manually select/pick the patient, completely defeating the whole purpose of
DICOM. The extent of that problem must be supported before making claims about
most vendors; it is not established by this planning interview.

## Who — audience

### Current delivery

- Orthodontic residents take the four modules over their training, one module per
  semester for a given cohort.
- Before M1, residents have experience collecting patient records in dental school.
- They know AI chat tools exist, but may not know the term large language model
  (LLM). Their use is mainly chat and copying/pasting information, without knowing
  how to connect the tools to services.
- Do not assume they have prepared orthodontic case presentations before M1.

These are the lecturer's working assessments of the audience, not a formal skills
survey.

### Broader intended audience

The course should also be purposeful for doctors working in smaller clinics,
including dentists, dermatologists and cardiologists. Orthodontic examples serve
the current residents; the underlying problems and explanations should remain
transferable beyond orthodontics.

### Limits of local workflow knowledge

The lecturer has not directly observed the residents' current workflows. Possible
examples include difficulty accessing images from practice-management software,
limited orthodontic integration, loosely organized shared drives, accidental data
loss and difficulty sharing records with colleagues or patients. These are
**unconfirmed possibilities**, not established descriptions of the school's
systems. Do not name a local product or present these scenarios as observed facts
without confirmation.

## What — content

Use the existing slides as starting material, keeping and adapting what serves the
purpose and identifying gaps. Slide retention is a preference, not a prohibition
on moving or changing slides when the argument requires it.

### Across the four modules

- Clinical workflow problems and how clinical-informatics standards can address
  them sustainably.
- How standards are formed; clinicians' participation; use cases and functional
  profiles, what they are and how they work; where clinicians can contribute.
- Current concepts and terminology, including HL7 FHIR, so clinicians can follow
  relevant discussions rather than remain outside them.
- Enterprise imaging and DICOM terminology: studies, series, instances, accession
  numbers, picture archiving and communication systems (PACS), querying,
  retrieving and pushing images.
- Clinical terminology and coding: approaches to consistent meaning, including
  basic SNOMED and ICD code sets.
- Patient identification across systems: the scale of the harmonization problem
  and approaches to managing it.

This is an approved content scope, not a final allocation or detailed syllabus for
M2–M4. Terms listed here identify topics to explain; they are not assumed resident
prerequisites.

### M1's role

Expose problems residents may not yet recognize, make them aware of those problems
through examples, then briefly introduce how clinical informatics can address
them. Give a quick overview of the approaches and lead into the later modules so
residents know what is coming.

M1 is problem awareness and orientation, not a compressed implementation course.
Its main message has not yet been selected. In particular, the earlier proposed
case-presentation AI task is not an approved hook: the audience baseline does not
establish prior orthodontic case-presentation experience.

## When — time

- Each cohort progresses through the modules, one module per semester.
- The lecturer gives two lectures per semester, described as M1/M3 and M2/M4.
- Plan for **45 minutes of presentation plus questions within a one-hour session**.
- Extra time after a session is sometimes available. A session might stretch to
  75 minutes, with 60 minutes plus questions, but the design must not depend on it.

This is a delivery target, not a timed rehearsal. The earlier M1 script's
60-minute allocation remains a proposal to reconcile with this target.

## Where — setting

The current delivery is in person at CWRU's orthodontic school, in the Cleveland
Clinic building described by the lecturer. Rooms are modern, with a large screen,
wireless presentation connectivity and HDMI as a fallback.

Residents have computers and can be asked to bring them for a planned workshop.
A workshop is being considered for one module; the module and activities have
not yet been selected. Do not assume laptops are required for every lecture.

Keep the specific presentation date, room and calendar details in the associated
event record rather than treating them as permanent course-design constraints.

## Boundary with B — messages

The framework above is accepted. The [main messages](B-main-messages.md) document
records the lecturer's course-level intent and distinguishes draft wording from
selected messages. Individual module messages, supporting arguments and slide
messages are **not yet agreed**. Continue with the lecturer's interview to collect
those decisions; do not promote earlier agent-proposed wording into an approved
message.
