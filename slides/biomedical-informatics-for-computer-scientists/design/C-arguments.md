# C — Explanatory argument

**Status: supporting points 0–4 approved by the lecturer; detailed development
has been implemented in the separately authorized deck described in D.**
This document organizes the design conversation around the
[approved main message in B](B-main-messages.md#approved-main-message) and the
[content scope in A](A-five-questions.md#what--content). It is an edited record of
that discussion, not a verbatim chat transcript. The approved outline below
supersedes the earlier three-part grouping. The subpoints develop that outline;
D records the concrete slides, examples and timing allowances.
Original teaching material is preserved in the separate CS Club source archive;
this argument document does not generate or update HTML slides.

## Approved supporting points

0. **History — This is an established field, not a recent invention.**
   A brief account of where clinical informatics came from, how it developed,
   and why students encounter different names for it. Use the history in Mark's
   Georgia Tech classes as starting material to check.
1. **Standards — Decades of work have produced shared ways to represent clinical information and make systems work together.**
   Explain the different approaches, how clinical needs shape them, and why their
   breadth, flexibility and continued evolution matter to developers.
2. **Existing software and tools — Those standards already have implementations students can explore and build on.**
   Tour useful software, development tools and infrastructure. The tour can
   emphasize breadth and discovery without connecting every tool to every other
   tool or placing each one in a single architecture.
3. **Challenges — Those foundations help, but clinical information still presents difficult computing problems worth investigating.**
   Establish what makes the problems distinctive in healthcare, what existing
   approaches accomplish, and where limitations remain.
4. **Collaboration — There is an active community developing these foundations and making implementations work together.**
   Convey the shared purpose and enjoyment of that work, with Connectathons
   making the community tangible.

The central relationship is reuse **and** improvement with other people. This is
not a claim that students need persuading that healthcare has hard problems.
The aim is discovery of existing resources, basic conceptual connections and the
people working on them. “Fits together” means a broad understanding of the roles
of standards, software, clinical information and collaboration—not a complete map
of all the tools shown. The lecturer's “fire hydrant” approach to the tools tour
is intentional: abundance can invite curiosity and later exploration without
requiring students to absorb every detail during the lecture. These points
support B; they do not replace its approved sentence.

History is a brief orientation before the main sections, not an equally large
chapter. The subpoints below explain the approved supporting points.
Source links identify existing teaching material, not independent verification
of every technical claim.

## 0. History

- **Computing in healthcare has a long history.** Use a few checked milestones
  from Mark's Georgia Tech classes to show when the work began, what people were
  trying to accomplish and how the field developed. D selects early hospital
  records, imaging and MYCIN; this is not a chronology of every standard.
- **Names vary; clarify the conversation.** Use a Venn diagram to orient clinical-facing
  names, technical-facing labels and shared biomedical/health-informatics terms.
  Distinguish formal definitions from colloquial usage rather than assigning
  professions exclusive ownership. Medical informatics can have broader usage too.
  The practical takeaway is permission to ask whether a speaker means providers
  and doctors, vendors and technical teams, or both—not taxonomy to memorize.
- **Today's resources are accumulated work.** Connect the historical introduction
  to the standards, implementations and communities students are about to see.
  The discovery is that they are entering an established field, not a blank slate.

Existing material: [naming distinctions](../../2026-cs-club-biomedical-informatics/slides/names-are-messy.html) and
[scope heuristics](../../2026-cs-club-biomedical-informatics/slides/fast-heuristics.html). Georgia Tech history excerpts
are selected, source-checked and linked in D.

## 1. Standards

- **Clinical needs give the technical work its purpose.** Explain the progression
  from clinicians' use cases and functional requirements to technical standards
  and implementation guidance. Professional associations such as the American
  Dental Association can publish clinical requirements; developers and standards
  specialists help translate needs into implementable rules. Use this as a
  conceptual path, not a mandatory identical process for every standards body.
- **Different standards address different parts of the problem.** Introduce DICOM
  for imaging information and services, HL7 v2 for messaging, FHIR for resource-based
  exchange and APIs, and openEHR for the persistent clinical record's logical
  structure and model-driven tooling. Include SNOMED CT as a clinical terminology.
  Explain their roles and overlap rather than cataloguing syntax. Compare v2's
  message segments with FHIR's independently identifiable resources, not their
  endpoint roles. Locate v3 messaging, CDA/C-CDA and IHE document-sharing profiles
  alongside these examples. Transition and coexistence illustrate a changing domain,
  not a simple replacement chain.
- **openEHR illustrates a different architectural approach.** Contrast exposing a
  conformant exchange interface over an internally different database with building
  around shared clinical objects, archetypes and templates. Other standards also
  have information models; openEHR does not require identical physical database
  tables or storage engines.
  Show real visual template-building tools: select reusable archetypes, inherit
  their modeled constraints, refine a template and export an OPT for a repository.
  Link programmatic class generation, REST storage and AQL rather than replacing
  the tool demonstration with a list of clinical fields. Describe “medical data
  types” as an analogy; explicit models can guide AI coding without guaranteeing
  clinical completeness or correct generated code.
- **A changing clinical domain needs adaptable standards.** Connect extensibility
  and amendments to specialties, workflows, jurisdictions and evolving knowledge.
  DICOM change proposals are a candidate example of an established amendment
  process. Check exact process and release claims before projection.
- **Implement the role, not the entire universe.** Explain deliberately scoped
  implementation: select the capabilities an application needs and meet their
  applicable requirements. Profiles, implementation guides, capability declarations
  and conformance statements help describe scope; they are not interchangeable
  mechanisms or permission to ignore requirements. Frameworks can grow modularly.
  Contrast selecting healthcare roles with fulfilling a general UTF-8 decoder's
  complete contract: valid sequence lengths, continuation/range rules and invalid
  input detection. Do not equate role selection with incomplete implementation,
  or general decoding with every Unicode text-processing feature.

Existing material: [resource overview](../../2026-cs-club-biomedical-informatics/slides/resources.html),
[DICOM](../../2026-cs-club-biomedical-informatics/slides/dicom.html), [objects and worklist](../../2026-cs-club-biomedical-informatics/slides/dicom-iods-mwl.html),
[HL7 v2](../../2026-cs-club-biomedical-informatics/slides/hl7v2.html), [HL7 v3](../../2026-cs-club-biomedical-informatics/slides/hl7v3.html),
[FHIR](../../2026-cs-club-biomedical-informatics/slides/fhir.html), [implementation-guide tooling](../../2026-cs-club-biomedical-informatics/slides/fhir-ig.html)
and [openEHR](../../2026-cs-club-biomedical-informatics/slides/openehr.html). Retention of individual syntax examples,
including HL7 v3, remains open.

## 2. Existing software and tools

Keep the SNOMED browser tour focused on Search, Concept Details and Taxonomy,
using real guide screenshots and navigation links. Reserve patient-ID and
terminology synchronization/translation problems for the later Challenges
attention-getter; mark that boundary in presenter-only cues, not spoken spoilers.

- **First show what shared infrastructure enables.** Use the deliberately simplified
  image-server/clinical-data-server picture with applications using their services.
  Show an appealing capability, such as retrieving an imaging study with context
  or accessing clinical data through an existing interface. This is a basic
  conceptual connection, not a production blueprint or a required architecture
  for every tool in the tour.
- **Clinical modeling has tools students can explore.** Tour openEHR's clinical-model
  repositories and modeling tools: inspect a clinical object, its structure and
  constraints, and the possibilities for building repositories and applications
  from those models. Verify any selected query or application-generation example
  against the actual tool rather than promising automatic application creation.
- **Clinical meaning can be explored, not just read about.** Use a SNOMED browser
  to make the terminology tangible. Show what browsing concepts and relationships
  offers a developer; save the harder reconciliation problem for Challenges.
- **There is working software for exchange, imaging and development.** Tour selected
  FHIR exploration/implementation-guide tools, DICOM reference browsers and
  libraries, command-line utilities, viewers and archives. Starting candidates
  already in the deck include DCMTK, dcm4che, Weasis, Horos, Orthanc and dcm4chee.
  Distinguish machine-readable specifications from patient records, and libraries
  from running services and applications. Additional tools remain to be researched.
- **Abundance is part of the point.** Each stop needs a short explanation of what
  the tool does and why it is interesting, not an integration lesson linking it
  to all the others. Let students discover the range and follow links later.
  This is a tour, not training to install or master every tool; public browsing
  also does not establish unrestricted licensing or clinical suitability.

Existing material: [infrastructure](../../2026-cs-club-biomedical-informatics/slides/common-infrastructure.html),
[openEHR tools](../../2026-cs-club-biomedical-informatics/slides/openehr.html), [SNOMED CT](../../2026-cs-club-biomedical-informatics/slides/snomed.html),
[FHIR](../../2026-cs-club-biomedical-informatics/slides/fhir.html), [FHIR tooling](../../2026-cs-club-biomedical-informatics/slides/fhir-ig.html),
[DICOM references](../../2026-cs-club-biomedical-informatics/slides/dicom-browsers.html),
[machine-readable resources](../../2026-cs-club-biomedical-informatics/slides/dicom-machine-readable.html),
[DCMTK](../../2026-cs-club-biomedical-informatics/slides/dcmtk.html), [dcm4che/archive](../../2026-cs-club-biomedical-informatics/slides/dcm4che.html) and
[viewers and servers](../../2026-cs-club-biomedical-informatics/slides/weasis-horos.html). These are starting assets,
not a selected demonstration list or evidence of a combined working application.

## 3. Challenges

- **Patient safety is a responsibility, not an optional interest.** Dedicate a slide
  to the consequences of poor software. Leveson and Turner's investigation records
  six known Therac-25 radiation-overdose accidents in 1985–1987, with deaths and
  serious injuries. Explain interacting software, system-safety and organizational
  failures rather than attributing everything to one careless programmer.
  Keep the lecturer's separate account of developers getting patient IDs wrong
  close to his wording, without inventing a resulting injury. A wrong association
  can put another person's information into a clinical decision. Standards and
  a successful interoperability test do not establish clinical safety by themselves.
  The lecturer invites technically enthusiastic people who accept this responsibility,
  not those who dismiss it. Historical source:
  [Leveson and Turner, *An Investigation of the Therac-25 Accidents* (1993)](https://web.stanford.edu/class/archive/cs/cs295/cs295.1086/papers/Therac-25.pdf).

Introduce these after useful applications and the tools tour. Patient identity,
terminology and compatibility come from the confirmed brief; the lecturer has
also required explicit safety-critical responsibility and its own slide.

- **Patient identity is not one universal database key.** Explain local identifiers
  and the difficulty of relating records across independently operated systems.
  Introduce patient identity cross-reference managers (PIX managers) as an existing
  approach to relating identifiers, not a guarantee of correct person matching.
  Develop a concrete case showing an existing approach and a remaining limitation.
- **Shared clinical meaning takes more than matching strings.** Explore differing
  terms, codes and representations, with terminology services as existing support
  for working with them. Distinguish this semantic problem from patient matching;
  neither is merely a lookup that removes all uncertainty.
- **Context and provenance remain relevant, but not a basic units lesson.**
  Preserve clinically meaningful context in the selected examples; the lecturer
  rejected the standalone measurement/units slide as too elementary for CS students.
- **Improvement must coexist with care already in progress.** Explain why deployed
  systems, historical records and ongoing workflows constrain replacement and
  backward compatibility. Relate this to identity, meaning and evolving standards
  rather than adding an isolated technology chronology. Clinical consequences make
  validation and continuity part of the engineering challenge.
- **Existing approaches leave room for investigation.** For selected examples,
  identify what works, what remains cumbersome or limited, and a specific question
  worth exploring. Complexity alone does not prove a problem is unsolved. The
  conclusion is neither “everything is solved” nor “discard the old infrastructure.”

Existing material: [SNOMED CT](../../2026-cs-club-biomedical-informatics/slides/snomed.html),
[integration and upgrade problems](../../2026-cs-club-biomedical-informatics/slides/problems.html) and
[DICOM objects/worklist](../../2026-cs-club-biomedical-informatics/slides/dicom-iods-mwl.html).
The lecturer's [metadata examples in A](A-five-questions.md#why--purpose) offer
possible context cases; they remain attributed experience, not a vendor survey.
The implemented identity and terminology examples are recorded in D, with
synthetic identifiers and sourced clinical descriptions kept distinct.

## 4. Collaboration

- **The foundations are maintained by people working together.** Connect clinicians'
  domain knowledge with developers' implementation work and standards specialists'
  coordination across organizations. This gives the earlier standards process a
  human face rather than repeating its technical steps.
- **Connectathons make collaboration visible.** Explain how teams bring
  implementations, test exchange with other teams and investigate problems
  together. Introduce IHE (Integrating the Healthcare Enterprise) as an organizer
  of workflow profiles, test tools and such events. The lecturer's “professional
  LAN parties” analogy conveys the social, technically enthusiastic atmosphere,
  while the work remains serious interoperability testing.
- **Shared purpose can make difficult work enjoyable.** Preserve the lecturer's
  experience of collaborating across organizations and countries to improve
  healthcare. The ISS/Antarctica analogy is optional atmosphere, not a claim that
  commercial interests, borders or institutional constraints disappear. Enjoyment
  comes from the intellectual work and people, not treating patients as experiments.
- **Students can investigate existing work rather than start alone.** Offer routes
  to explore tools, communities, standards work and further learning. Check the
  actual access and participation conditions before recommending particular routes.
  No student assignment, event attendance or project commitment is implied.

Existing material: [Module 3 Connectathon photographs and notes](../../orthodontic-informatics/module3/slides/connectathons.html),
[course](references/further-learning-course.html) and
[books](references/further-learning-books.html). Check image permissions and selected
event details before reuse. Photographs illustrate the setting, not product results;
participating in an event does not establish suitability for every clinical use.

## Earlier source inventory and implementation decisions

This inventory records the earlier design inputs and questions that led to D.
Its development column is retained as design rationale, not an outstanding task
list. D and the linked implemented slides record the selected examples, omissions,
visuals and source checks. Paths are relative to this document; archived source
text alone does not establish a technical claim's accuracy.

| Role in the argument | Existing material | Development needed |
| --- | --- | --- |
| History and orientation | [Naming distinctions](../../2026-cs-club-biomedical-informatics/slides/names-are-messy.html), [scope heuristics](../../2026-cs-club-biomedical-informatics/slides/fast-heuristics.html) | Select and verify a few milestones from the Georgia Tech material; keep taxonomy brief. |
| Motivation | [Integration problems](../../2026-cs-club-biomedical-informatics/slides/problems.html), [repeated work](../../2026-cs-club-biomedical-informatics/slides/wasted-resources.html), [A's Why](A-five-questions.md#why--purpose) | Use the lecturer's motivation without claiming universal vendor behavior. Qualify the current all-to-all integration-count and “every vendor” assertions before reuse. |
| Infrastructure and applications | [Systems/devices diagram](../../2026-cs-club-biomedical-informatics/slides/common-infrastructure.html), [viewers and servers](../../2026-cs-club-biomedical-informatics/slides/weasis-horos.html), [FHIR access](../../2026-cs-club-biomedical-informatics/slides/fhir.html) | Develop the simplified two-server map and a useful connected application example. These are not yet a demonstrated workflow. |
| Standards variety | [Resource map](../../2026-cs-club-biomedical-informatics/slides/resources.html), [DICOM](../../2026-cs-club-biomedical-informatics/slides/dicom.html), [objects/worklist](../../2026-cs-club-biomedical-informatics/slides/dicom-iods-mwl.html), [HL7 v2](../../2026-cs-club-biomedical-informatics/slides/hl7v2.html), [HL7 v3](../../2026-cs-club-biomedical-informatics/slides/hl7v3.html), [openEHR](../../2026-cs-club-biomedical-informatics/slides/openehr.html) | Explain differing approaches, especially persistence versus exchange; select only syntax detail serving that explanation. |
| Flexibility and scope | [FHIR profiles](../../2026-cs-club-biomedical-informatics/slides/fhir.html), [implementation-guide tooling](../../2026-cs-club-biomedical-informatics/slides/fhir-ig.html) | Add the explicit selective-implementation explanation and a checked bounded comparison. Qualify the note that an implementation always implements an implementation guide rather than “raw FHIR.” |
| Practical reuse | [DICOM references](../../2026-cs-club-biomedical-informatics/slides/dicom-browsers.html), [machine-readable resources](../../2026-cs-club-biomedical-informatics/slides/dicom-machine-readable.html), [DCMTK](../../2026-cs-club-biomedical-informatics/slides/dcmtk.html), [dcm4che/archive](../../2026-cs-club-biomedical-informatics/slides/dcm4che.html) | Show what individual tools offer without requiring a complete tool-by-tool integration map. Distinguish machine-readable specifications from patient records. |
| Prototype context | [Prototype tools](../../2026-cs-club-biomedical-informatics/slides/prototype-tools.html) | Decide whether this supports the argument or belongs outside the main path. Do not infer clinical suitability from a language/product name alone. |
| Remaining complexity | [SNOMED CT](../../2026-cs-club-biomedical-informatics/slides/snomed.html); [upgrade/integration problems](../../2026-cs-club-biomedical-informatics/slides/problems.html) | Develop identity cross-reference, terminology-service and backward-compatibility examples after applications. |
| People and entry points | [Module 3 Connectathons](../../orthodontic-informatics/module3/slides/connectathons.html), [course](references/further-learning-course.html), [books](references/further-learning-books.html) | Develop the collaborative-community explanation and a task-oriented resource map. Check any selected event details and image reuse. |
| Opening and closure | [Archived title layout](../../2026-cs-club-biomedical-informatics/slides/title.html); course/books are preserved later follow-up sources, not archive manifest entries | Develop the introduction, preview, transitions, review and conclusion from the approved points and reviewed subpoints. There is no dedicated synthesis slide in the archived manifest. |

## Delivery boundary

D records the selected 37-slide sequence, exact examples, media, complete notes
and a calculated 61-minute budget; fitting the one-hour target needs rehearsal. The default local guide diagrams make the tour
usable without live pages; the archival-film link is optional. No connected clinical
deployment or student installation is promised. Earlier Georgia Tech research
remains supporting reference, not a requirement to add an OMOP/AI chapter.
The remaining human task is rehearsal and any resulting lecturer revisions.

The review should test whether the examples establish B's message and fit A's
scope. It should not equate standards mentioned with concepts explained, or a
planned time budget with a rehearsed delivery.
