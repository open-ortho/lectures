# Sourced fallback cards

Supplementary author-created teaching summaries, **not screenshots, application output or complete specifications**. The implemented tour now uses real tool/documentation captures where seeing the interface is the lesson; consult the slide HTML and adjacent capture source notes for the current route. Keep a visible source link, version and “condensed teaching view” label; use the cards when a live page is unavailable or reproduction rights are not established. The openEHR card is an adaptation under CC BY-SA 4.0; the other cards do not reproduce the protected source page layouts. No clinical deployment or validation claim is made.

## Historical-film fallback

**Hospital computing was already being investigated in the 1960s**

| 1961 | 1964 | 1966 |
| --- | --- | --- |
| Joint hospital–IBM study: reduce paperwork | Fifteen input/output terminals installed | Date of the film, according to its uploader |

**Suggested spoken summary:** “This historical film describes a hospital–IBM study begun in 1961 to reduce paperwork, and fifteen terminals installed in 1964. The film itself is described as dating from 1966. We are not claiming this was the first electronic record.”[1]

Source: [ACMI2008, “1961 electronic medical records”](https://www.youtube.com/watch?v=t-aiKlIc6uk). The implemented slide pairs its timeline with the official YouTube player. Click Play to watch inside the slide; keep the timeline visible if playback fails. No screenshot is needed for this fallback. The first 45 seconds contain the study and terminal dates; the sentence beginning about the admitting department continues beyond the cut.[1]

## Early-imaging fallback

**Imaging hardware came before shared image exchange**

`1971 clinical CT trials → 1983 ACR–NEMA committee → 1985 ACR–NEMA 300 → 1993 DICOM`[50][51]

Use the existing public-domain EMI photograph if available. Otherwise the timeline alone works. Do not equate the photographed unit with the museum's 1971 installation. Optional MRI link: the museum's 1983 Mallard scanner; no copied museum photographs.[9][45]

## Connectathon fallback

**Bring implementations. Test with other teams. Debug together.**

`Implementation A ↔ shared test case ↔ Implementation B`

`Evidence → independent monitor → feedback → fix and retest`

**Suggested spoken summary:** “Teams run structured, supervised interoperability tests against other implementations. Monitors assess evidence. Participants can correct problems during the event and test again.”[5][15]

This is an authored conceptual diagram, **not an event photograph, product certification or actual test result**. The separate photo slide now shows IHE's existing photograph and Rennes 2019 as lecturer-requested attributed illustrations; see [photo provenance](../../../../../assets/img/connectathon-photographs.source.md). [RSNA's 2022 Montreux photograph](https://www.rsna.org/news/2022/october/ihe-connectathon) remains link-only. The whitepaper supplies the testing process and additional photographs on its cover; link-only.[5][21]

## DICOM-browser fallback

**CT Image → CT Image module → KVP**

| Field | Condensed fact |
| --- | --- |
| Tag / keyword | `(0018,0060)` / `KVP` |
| Type in this module | `2` — present; may be empty when unknown |
| Value representation | `DS` — Decimal String |
| Value multiplicity | `1` |
| Meaning | X-ray generator peak kilovoltage |

**Suggested spoken summary:** “The browser lets us move from a CT image object through its module to a defined attribute, including its type and representation. This is specification data, not a patient's scan.”[3][17][58]

Live link: [Innolitics KVP](https://dicom.innolitics.com/ciods/ct-image/ct-image/00180060). Authority: [PS3.3 table C.8-3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.html#table_C.8-3), with [PS3.6 registry](https://dicom.nema.org/medical/dicom/current/output/chtml/part06/chapter_6.html). The implemented slide instead uses a lecturer-requested clickable screenshot of the Rows page; see [capture provenance](../../../../../assets/img/innolitics-dicom-browser-rows.source.md). This KVP card remains an alternative fallback, not the current slide. The browser says it synced on 18 April 2024; current official text was 2026e at inspection. The multi-energy caveat differs, so omit it from the short spoken tour and consult the official standard for implementation.[3][17]

## openEHR-model fallback

**A reusable model of blood pressure**

`openEHR-EHR-OBSERVATION.blood_pressure.v2` · revision **2.0.17**, published.[4]

| Area | Selected model facts |
| --- | --- |
| Data | Systolic (`at0004`), Diastolic (`at0005`) |
| Occurrences | Each `0..1` — optional in the archetype |
| Value | Quantity; UCUM `mm[Hg]`; magnitude `0..<1000`; precision `0` |
| State | Position and confounding factors |
| Protocol | Measurement method |

**Suggested spoken summary:** “This public model already distinguishes the measurements, their units and constraints, and the circumstances of measurement. A template can further constrain it for a particular use. These are allowed model values, not a normal clinical range.”[4][56]

Source: [openEHR CKM 1013.1.3574](https://ckm.openehr.org/ckm/archetypes/1013.1.3574). **Credit this card:** “Condensed teaching adaptation of openEHR Blood pressure v2, revision 2.0.17. © openEHR Foundation; original author Sam Heard; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: selected fields condensed; terminology bindings omitted. Not the complete model.” The model contains SNOMED CT content subject to separate rights; this card intentionally does not copy those bindings.[4]

## Terminology-browser fallback

**One concept can have several descriptions—and relationships to other concepts.**

`Description A ↘`

`Description B → clinical concept → related concept`

**Suggested spoken summary:** “A terminology browser lets us explore concepts, their descriptions and their relationships. Matching words is not the same as checking clinical scope. Browsing and implementation licensing are separate questions.”[14][52]

This generic card contains **no copied terminology identifiers, preferred terms, hierarchy or screenshot**. Link to the [SNOMED International browser](https://snomedbrowser.org/) and [licensing information](https://www.snomed.org/get-snomed). Concrete tour target for the lecturer to inspect after reviewing applicable terms: the US Edition “Hypertensive disorder” concept on BioPortal, linked in the media guide. Do not present its secondary-source text as a verified live International Edition relationship view.[14][19]

## FHIR-profile fallback

**A profile narrows the base resource**

| Selected element | FHIR R4 Patient 4.0.1 | US Core Patient 6.1.0 |
| --- | --- | --- |
| `identifier` | `0..*` | `1..*`, Must Support |
| `name` | `0..*` | `1..*`, Must Support |
| `gender` | `0..1` | `1..1`, Must Support |
| `birthDate` | `0..1` | `0..1`, Must Support |

**Suggested spoken summary:** “Here is one resource and one versioned US profile of it. The profile makes selected elements mandatory. Notice that Must Support does not mean every element must occur in every instance: birthDate remains optional.”[7][8]

Sources: [R4 Patient](https://hl7.org/fhir/R4/patient.html), [US Core 6.1.0 Patient](https://hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-patient.html). These are selected constraints, **not a complete profile or validation result**. The official US Core example's `meta.profile` names the canonical profile URL; no example was submitted to a server. [FHIR license: CC0, with trademark and third-party-IP caveats.](https://hl7.org/fhir/R4/license.html)[11]

## Toolkit fallback

**A DICOM utility can inspect a file**

```sh
dcmdump +P 0010,0020 +P 0018,0060 synthetic-metadata.dcm
```

Use [`../../../examples/dcmtk-dcmdump-output.txt`](../../../examples/dcmtk-dcmdump-output.txt) for the **actual recorded output**, not a retyped transcript. It prints the synthetic patient identifier and a KVP value of `120`. DCMTK 3.6.9 ran successfully. The fixture has no pixels and is **not a complete conformant CT Image object**. `dcmdump` parses and prints; that does not validate image-object conformance.[22][23]

## Tool-abundance fallback

| Explore | Role / safe tour boundary |
| --- | --- |
| [SUSHI](https://fshschool.org/docs/sushi/) | FSH → FHIR artifacts; documentation only, not run |
| [FHIR IG Publisher guidance](https://build.fhir.org/ig/FHIR/ig-guidance/using-templates.html) | Render a guide and review quality feedback; CI guidance, not a pinned publication |
| [FHIR validator](https://validator.fhir.org/) | UI opened read-only; currently defaults to R5; no input submitted |
| [dcm4che](https://www.dcm4che.org/) | Java toolkit and command-line utilities; documentation only |
| [Orthanc](https://www.orthanc-server.com/) / [dcm4chee](https://github.com/dcm4che/dcm4chee-arc-light) | DICOM servers / archives; not installed or exercised |
| [Weasis](https://weasis.org/en/index.html) / [Horos](https://horosproject.org/) | Viewers; no patient images opened |

Roles are sourced from their documentation, **not demonstrated interoperability or clinical fitness**.[24][25][39]

## Gazelle-docs fallback

`Register profile / actor / options → select test and partners → execute → attach evidence → monitor review`

`Where configured: sender → proxy capture → receiver`

This is an authored explanation of documented tooling, not a screenshot of a test run. The public Test Management and Proxy manuals were inspected; no login, channel creation, test run or message retrieval was attempted.[37][38]

## Sources

[1] https://www.youtube.com/watch?v=t-aiKlIc6uk
[3] https://dicom.innolitics.com/ciods/ct-image/ct-image/00180060
[4] https://ckm.openehr.org/ckm/archetypes/1013.1.3574
[5] https://www.ihe-europe.net/sites/default/files/Wp_Connectathon_2020_V00.pdf
[7] https://hl7.org/fhir/R4/patient.html
[8] https://www.hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-patient.html
[9] https://commons.wikimedia.org/wiki/File:Emi1010.jpg
[11] https://hl7.org/fhir/R4/license.html
[14] https://www.snomed.org/get-snomed
[15] https://www.ihe.net/testing/connectathon
[17] https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.html
[19] https://bioportal.bioontology.org/ontologies/SNOMEDCT
[21] https://www.rsna.org/news/2022/october/ihe-connectathon
[22] https://support.dcmtk.org/docs/dcmdump.html
[23] https://support.dcmtk.org/docs/dump2dcm.html
[24] https://fshschool.org/docs/sushi
[25] https://validator.fhir.org
[37] https://connectathon.ihe-catalyst.net/gazelle-documentation/Test-Management/user.html
[38] https://connectathon.ihe-catalyst.net/gazelle-documentation/Proxy/user.html
[39] https://www.dcm4che.org
[45] https://collection.sciencemuseumgroup.org.uk/objects/co135225/mallard-mri-body-scanner-aberdeen-scotland-1983
[50] https://collection.sciencemuseumgroup.org.uk/objects/co134790/emi-ct-brain-scanner
[51] https://www.dicomstandard.org/history
[52] https://www.nlm.nih.gov/healthit/snomedct/faq.html
[56] https://raw.githubusercontent.com/openEHR/CKM-mirror/0b9fb3bb109e34595aec28a5c1298335529a1727/local/archetypes/entry/observation/openEHR-EHR-OBSERVATION.blood_pressure.v2.adl
[58] https://dicom.nema.org/medical/dicom/current/output/chtml/part05/sect_7.4.3.html
