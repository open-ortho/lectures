# Media and concrete examples

Checked **2026-12-02** for `2026-12-biomedical-informatics-for-computer-scientists`.
Reusable images and their `.source.md` provenance records live in the shared
[`assets/img/`](../../../../../assets/img/) bucket. Lecture-specific data and
synthetic fixtures live in [`examples/`](../../../examples/); this directory
contains preparation notes and Markdown source citations, not runtime media. File paths
below resolve from this directory. Moving a file does not change its reuse rights.

Use the capture `.source.md` files beside the shared images for implemented media decisions, [sources.md](sources.md) for research citations, and [fallback-cards.md](fallback-cards.md) for supplementary authored visual content. Captures below are genuine public documentation views, not fabricated interfaces. Raw inspection frames, browser traces and source-page text are outside the repository; displayed teaching media and its reuse limits are recorded below. No patient records, login or external application mutation was used.

## Usable files

| File | Reuse / use |
| --- | --- |
| `../../../../../assets/img/emi-ct-head-scanner.jpg` | Existing Commons public-domain photograph; do not duplicate. Source and credit already in adjacent `.source.md`. |
| `../../../../../assets/img/fhir-r4-patient-structure.png` | Genuine R4 4.0.1 Patient structure capture, 1440 × 1000. CC0 specification content; retain source/version caption. |
| `../../../../../assets/img/innolitics-dicom-browser-rows.png` | Genuine 1440 × 900 browser capture; clickable teaching illustration. See its adjacent `.source.md` for provenance and copyright attribution. |
| `../../../../../assets/img/openehr-archetype-designer-library.jpg` / `../../../../../assets/img/openehr-archetype-designer-units.jpg` | Genuine template-building manual screenshots; see [provenance](../../../../../assets/img/openehr-designer-screenshots.source.md). Links open the visual manual, not an authenticated editor session. |
| `../../../../../assets/img/snomed-browser-search.png` / `../../../../../assets/img/snomed-browser-details.png` / `../../../../../assets/img/snomed-browser-taxonomy.png` | Official browser-guide illustrations for slide 18; see [provenance](../../../../../assets/img/snomed-browser-screenshots.source.md). Not live release captures. |
| `../../../../../assets/img/fhir-us-core-patient-6.1.png` | Genuine US Core 6.1.0 Patient profile header / mandatory-elements capture, 1440 × 1000. No third-party terminology entries visible. |
| `../../../../../assets/img/fhir-patient-base-identifier.png` / `../../../../../assets/img/fhir-patient-us-core-identifier.png` / `../../../../../assets/img/fhir-patient-examples-formats.png` | Readable browser crops displayed on slide 19; see [capture sources](../../../../../assets/img/fhir-comparison.source.md). |
| `../../../examples/synthetic-metadata.dump` / `.dcm` | Author-created metadata-only fixture, no real patient and no pixels. Not a complete conformant image object. |
| `../../../examples/dcmtk-dcmdump-output.txt` | Exact stdout from DCMTK 3.6.9 on that fixture. Parsing, not conformance validation. |
| `fallback-cards.md` | Supplementary source-linked teaching summaries; implemented graphics live in the slide HTML. |
| `../../../../../assets/img/ihe-rennes-2019-official-composite.jpg` | Official Rennes retrospective image; slide shows its testing-floor half beside the existing North American photo. See [provenance](../../../../../assets/img/connectathon-photographs.source.md). No open-license claim. |

FHIR's CC0 statement does not waive trademarks or separately licensed third-party IP; the selected captures intentionally avoid coded third-party content. Nominative HL7® FHIR® use does not imply endorsement.[11]

## History film: use the player, not a downloaded excerpt

**Source:** ACMI2008, *1961 electronic medical records*. The uploader describes it as an excerpt from a **1966 film**; the narration dates the joint IBM study to **1961** and installation of **15 input/output terminals** to **1964**.[1]

**Verified playback:** An ordinary official no-cookie player embedded in a locally HTTP-served page played at 8.019, 20.016, 32.018 and 44.015 seconds. `end=45` was separately checked to stop at **45.004879 seconds**, paused, player state `0` (ended). Actual player duration was 130.581 seconds; page displays round to 2:10 or 2:11. No film stream was downloaded or saved to the repository.

```html
<iframe title="1961 electronic medical records — opening 45 seconds"
  data-src="https://www.youtube.com/embed/t-aiKlIc6uk?start=0&amp;end=45&amp;rel=0&amp;enablejsapi=1"
  referrerpolicy="strict-origin-when-cross-origin"
  allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>
```

Open slide 6 over HTTP(S), then click Play in its embedded YouTube player. It plays inside the slide and stops at 0:45; fullscreen is available. The slide uses `youtube.com/embed/` with `enablejsapi=1` so the installed Reveal runtime pauses playback when the slide is left. The separate no-cookie wrapper is an alternative, not a required navigation step. No film or screenshot is republished. The authored timeline in `fallback-cards.md#historical-film-fallback` remains the no-playback alternative. A watch link cannot enforce an end time; if used instead, stop manually at 0:45.

**Visuals actually inspected:**

| Approximate position | Actual visible scene |
| --- | --- |
| 0:08 | Outdoor “CHILDREN'S HOSPITAL / ADMITTING / CLINIC / EMERGENCY” sign, left arrow. |
| 0:20 | Suited man speaking outside a landscaped building; no terminal in this frame. |
| 0:32 | Large console with keyboard/control panel and a partly visible standing person in a clinical-style workroom. |
| 0:44 | Admitting-style counter: seated uniformed staff member, visitors and counter equipment. Small patient details are not readable. |

These are inspection descriptions, not identification of the people or proof of a machine's operation. The opening includes music and signage before narration. **At 0:45 the next sentence is in progress** (“The one in the admitting…”); the core 1961 and 1964 claims have already been stated. Retain the requested bounded opening, then summarize rather than implying it is a clean editorial scene ending.[1]

**Hospital-name caution:** the upload description says “Akron general hospital,” but the visible sign says Children's Hospital; Healthcare IT News and IBM's historical page refer to Akron Children's. Use “hospital–IBM study” in the timeline and avoid a first-ever-EHR claim. Do not silently merge the sources' differing labels.[1][32][33]

## Imaging history: existing reusable CT photo

The existing JPEG is byte-identical to current Commons `Emi1010.jpg` (source and rights recorded in its sidecar). The source author `philipcosson` released it to the public domain worldwide, with a fallback any-purpose grant where that dedication is not possible. Current source version is 640 × 480, shadows lightened by Bubba73.[9]

**Credit:** “Early EMI CT head scanner. Photo: Philip Cosson / Wikimedia Commons, public domain; shadows lightened by Bubba73.” Link to the Commons description. Visually inspected: patient couch, round scanning opening, surrounding electronics cabinets; labels are not readable enough to identify an exact unit. The filename alone is not model identification. Museum evidence supports clinical trials in 1971, not that this Commons photograph is that exact installation. The existing detailed `.source.md` preserves that distinction.[9][50]

**MRI companion:** the museum's *Mallard MRI body scanner, Aberdeen, Scotland, 1983* is a usable **link**, not a cleared image download. The page labels its pictures © The Board of Trustees of the Science Museum. Prefer the public-domain CT image and authored dates.[45]

## Connectathon photographs: attributed teaching use, not open-license media

### Existing North America JPEG

- **Exact local match:** `../../../../../assets/img/ihe_na_connectathon08.jpg` = IHE's [original JPEG](https://www.ihe.net/wp-content/uploads/2018/02/2.1-ihe_na_connectathon08.jpg), byte-for-byte, SHA-256 `574a14f720efcf8df1c77a2de6b8711739746d8da6ae77b52fec53a764f2391e`.
- **Original context:** [IHE International Connectathon](https://www.ihe.net/testing/connectathon/). It currently embeds this photograph with alt text “Connectathon.” Filename suggests 2008 but does not establish a capture date, named photographer or event location. Do not infer date from the 2018 upload path.[15]
- **Visual inspection:** long laptop-filled shared tables, IHE station signs including E2, participants working alongside each other. It shows a setting, not a test result.
- **Rights boundary:** no image-specific open license or republication permission found. IHE's copyright footer and the old course copy are not reuse grants. The lecturer requested this image as an attributed teaching illustration on the new photo slide; see [photo provenance](../../../../../assets/img/connectathon-photographs.source.md). No open-license claim is made.

### Existing 2022 GIF

- **Exact local match:** `../../../../../assets/img/IHE-Connectathon-2022-A.gif` = RSNA's [original GIF](https://www.rsna.org/-/media/images/rsna/news-articles/2022/october/ihe-connectathon-2022-a.gif?rev=9332803ac71d45eea59d1a8b769349be&la=en&h=312&w=500&hash=C72C6E029586BE04CB1386032D8044E5), byte-for-byte, SHA-256 `b42553346901ccae5d6235da842b274b2c066fed397b4524b642f89522eac989`.
- **Original context:** [RSNA News, 14 October 2022](https://www.rsna.org/news/2022/october/ihe-connectathon), first image caption “Connectathon in Montreaux” (source spelling). Article identifies the paired Montreux, Switzerland and Atlanta events. A separate second photograph is captioned Atlanta; do not swap them.[21]
- **Visual inspection:** crowded hall of laptop tables, mint-green-shirted participant foreground, high ceiling and elevated rear windows. Size 500 × 312.
- **Rights decision:** RSNA's terms allow downloading/copying for personal use but restrict publication/distribution; educational-resource language is **not a clear public-deck republication license**. **Link-only unless permission is obtained.** No new restricted copy enters this directory.[57]

### Public IHE whitepaper alternative

[The IHE Connectathon: What is it? How is it done?](https://www.ihe-europe.net/sites/default/files/Wp_Connectathon_2020_V00.pdf), 15 pages, cover **version 007, 28/11/2019** (not “2020 event photos”). Cover photograph captions run Vienna 2014, Luxembourg 2015, Bochum 2016, Venice 2017, The Hague 2018, Rennes 2019. It is an authoritative linked **source for the testing-process explanation**, not a newly cleared image collection. No explicit photo license was found. Use an authored teamwork / testing diagram from `fallback-cards.md#connectathon-fallback` and a visible “See event photographs” link.[5]

## Read-only tour 1: DICOM browser

**Exact route:** [CT Image CIOD](https://dicom.innolitics.com/ciods/ct-image) → [CT Image module](https://dicom.innolitics.com/ciods/ct-image/ct-image) → [KVP `(0018,0060)`](https://dicom.innolitics.com/ciods/ct-image/ct-image/00180060). The last URL opens the selected attribute directly. On **Details**, inspect Tag, Type, Keyword, VM and VR. Use **View in Standard** for official table C.8-3. The left tree may auto-scroll the selected row to the top, obscuring the object/module ancestors: state the path before entering the attribute page.[3]

**Checked facts:** KVP is Type 2 in the CT Image module, VR `DS`, VM `1`; its meaning is peak kilovoltage of the X-ray generator. Type 2 means the element is required but may have zero length when unknown; it is not optional. Browser example values 120/140/130 are reference examples, not patient measurements.[3][58][59]

**Important source drift:** Innolitics says synced **18 April 2024**. At inspection the official standard was **PS3.3 2026e**. The browser's multi-energy empty-value sentence is shorter; the official version adds the condition that the values differ across sequence items. Do not teach the shorter text as the current normative rule. Link to the standard, not a “current DICOM” screenshot.[3][17]

**Slide 16:** uses a genuine [Rows-page capture](../../../../../assets/img/innolitics-dicom-browser-rows.png) as a clickable teaching illustration, opening the live browser in a new tab. See [capture provenance](../../../../../assets/img/innolitics-dicom-browser-rows.source.md). The site's `X-Frame-Options: SAMEORIGIN` blocks embedding on the lecture site; do not strip the header or proxy the site to bypass it. The screenshot remains available if live access fails. This tour inspects the standard, not a clinical file. The KVP route above remains an alternative example, not the implemented slide's route.

## Read-only tour 2: openEHR visual template workflow

Slide 17 shows two real Archetype Designer manual images: choosing archetypes for a template and inspecting unit/constraint controls. Its linked workflow is CKM → visual template → exported OPT → EHRbase → REST/AQL. The [data-loading tutorial](https://docs.ehrbase.org/docs/EHRbase/openEHR-Introduction/Load-Data) supplies Java class-generation examples. These links demonstrate the documented workflow; no repository was deployed or clinical data submitted. Models supply existing rules, but templates still need clinical review and may need further constraints. Physical database tables are not designed in this editor.

The CKM details below remain a supplementary model example, not the current slide's visual design.

**Exact model:** [CKM 1013.1.3574](https://ckm.openehr.org/ckm/archetypes/1013.1.3574), `openEHR-EHR-OBSERVATION.blood_pressure.v2`, **revision 2.0.17, published**. The identifier and revision were verified on **Attribution**; **Header** shows purpose/use; **Data** shows fields/constraints. The live page was navigated successfully without logging in.[4]

**Bounded steps:** open the direct link → **Attribution** (ID, revision, license) → **Data** (Systolic and Diastolic) → optionally **State**. Do not edit, review, adopt, create a template or imply that a generated patient form has been demonstrated. The exact model is also in the official CKM mirror at commit `0b9fb3bb109e34595aec28a5c1298335529a1727`.[4][56]

**Selected checked terms:** Systolic `at0004`, Diastolic `at0005`; each optional `0..1`, `DV_QUANTITY`, UCUM `mm[Hg]`, magnitude `0.0..<1000.0`, precision `0`. The browser displays mmHg. The range is an allowed representation constraint, **not normal physiology**. State includes Position and confounding factors; the model supports more content than the two fields selected.[4][56]

**Rights / fallback:** model copyright © openEHR Foundation, original author Sam Heard, **CC BY-SA 4.0**. Its Attribution tab separately warns that implementations using SNOMED CT content need an appropriate Affiliate license. Do not treat all visible bindings as CC BY-SA. The supplementary authored card omits the SNOMED bindings and carries adaptation attribution; no unused JSON summary is bundled. No CKM UI screenshot is shipped.[4]

## Read-only tour 3: SNOMED concept, with limitations explicit

**Concrete target:** [BioPortal: SNOMED CT, US Edition / 38341003](https://bioportal.bioontology.org/ontologies/SNOMEDCT?p=classes&conceptid=38341003). Extracted page text identified preferred name “Hypertensive disorder,” with synonyms including “Hypertension,” “High blood pressure” and “Systemic arterial hypertension.” NLM MedGen independently displays these strings associated with the same SNOMED identifier. This checks an example of multiple descriptions for one concept; it does **not** establish a mapping to another code system.[18][30]

**Edition and release boundary:** this source is **US Edition**, not proof of the International Edition's current preferred term. BioPortal's unpinned summary returned both `2026_03_01` and, on a later retrieval, `2026_09_01` (source UMLS 2026AB; uploaded 25 November 2026). The concept URL is not release-pinned, so no particular release date is asserted for the inspected synonym list. No preferred-language refset acceptability was checked.[19]

**Actual access:** the official browser redirected to `snomedbrowser.org` and returned **405, IP blocked**. BioPortal's ordinary browser also returned Cloudflare 403; page content came from web extraction and the independently accessible NLM reference, not a verified interactive relationship view. Do not invent a successful official-browser capture, hierarchy or relationship demonstration. On a working lecturer browser: read/accept applicable exploration terms → choose a named release/edition → search `38341003` → inspect descriptions → relationships; **those later UI actions remain rehearsal steps, not completed tests**.

**Licensing:** the official browser's exploration sublicense permits exploring/evaluating but, for non-Affiliates, disallows using it to copy identifiers into records/documents and distributing/sharing content. BioPortal states UMLS licensing and SNOMED source restriction level 9. SNOMED International says Member-country use has no charge, but licensing/registration still matters and fees/conditions can apply elsewhere. Public access is not unrestricted data redistribution.[13][14][19]

**Slide 18:** uses lecturer-requested official browser-guide screenshots and guide links for a navigation-only tour. See [provenance](../../../../../assets/img/snomed-browser-screenshots.source.md). These are limited teaching illustrations, not an openly licensed terminology dataset or current-release evidence. Hold patient-ID, synchronization and translation/mapping hurdles for the later Challenges sequence; those examples are not part of this browser tour.

## Read-only tour 4: FHIR resource → profile → example → tools

**Pinned teaching versions:** [FHIR R4 Patient, 4.0.1](https://hl7.org/fhir/R4/patient.html) → [US Core Patient, 6.1.0](https://hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-patient.html). These are deliberate fixed teaching references, not claims about the newest release. R4 Patient is the base resource; the US profile further constrains it.[7][8]

**Checked in both rendered and computable definitions:**

| Element | R4 Patient 4.0.1 | US Core Patient 6.1.0 |
| --- | --- | --- |
| `identifier` | `0..*` | `1..*`, Must Support |
| `name` | `0..*` | `1..*`, Must Support |
| `gender` | `0..1` | `1..1`, Must Support |
| `birthDate` | `0..1` | `0..1`, Must Support |
| `identifier.system` / `.value` | Not made mandatory by this comparison | Each `1..1` within US Core's identifier |

The table above supplies supplementary constraints; slide 19 highlights identifier and its system/value children. **Must Support and mandatory presence are not synonyms**. The exact `StructureDefinition` JSONs were fetched and parsed; no validator conformance result is claimed.[47][48]

**Examples:** R4's [Patient example JSON](https://hl7.org/fhir/R4/patient-example.json.html) is “General Person Example,” id `example`, official name Peter James Chalmers. The example is linked at its source, not bundled as unused local JSON; it is informative data, **not an API response**. US Core's [Patient example](https://hl7.org/fhir/us/core/STU6.1/Patient-example.html) shows Amy V. Baxter with an old Shaw name; its JSON's `meta.profile` points to `http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient`. The latter full example includes third-party terminology; link to it rather than distributing its full JSON here.[12][28][49]

**Slide 19:** shows readable, linked crops of the base identifier and the US Core Differential identifier/system/value rows side by side, plus the Examples format table. Open the profile and switch Differential/Snapshot to distinguish changes from the complete resulting structure. XML, JSON and Turtle are serializations, not programming languages. The captions supply the fixed release identities. SUSHI compiles FHIR Shorthand; IG Publisher generates documentation/package/QA, and the linked auto-builder can rebuild configured public GitHub guides. These are documented capabilities, not executed guide builds.

**Tools:** [Guide registry](https://fhir.org/guides/registry/) finds guides; [SUSHI](https://fshschool.org/docs/sushi/) converts FSH to FHIR artifacts; [IG Publisher guidance](https://build.fhir.org/ig/FHIR/ig-guidance/using-templates.html) describes guide publication/quality feedback. Publisher guidance is a changing CI build, not a normative FHIR release.[24][27][29]

[Public validator](https://validator.fhir.org/) was opened read-only; it displayed validator-wrapper 1.0.86 / validator 7.0.3 and an **R5 default preset**. Do not submit the R4 example without explicit R4 / guide selection. No resource was entered/uploaded and no Validate button pressed. Validation checks rules, not clinical correctness or production authorization.[25][26]

**Reuse captions:** “HL7® FHIR® R4 (4.0.1), Patient structure, CC0; captured 2 December 2026, [source](https://hl7.org/fhir/R4/patient.html).” / “US Core 6.1.0, Patient profile, based on FHIR R4; CC0; captured 2 December 2026, [source](https://hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-patient.html).” HL7 and FHIR are registered trademarks of Health Level Seven International; their use does not constitute endorsement.[11]

## Real DCMTK example

The local Nix package resolved to **DCMTK 3.6.9**, `dcmdump v3.6.9 2024-12-11`, host x86_64-Linux. The public online manuals currently describe newer versions, so do not relabel the actual execution as 3.7.x.[22][23]

From the lecture's [`examples/` directory](../../../examples/), with those utilities
on PATH (see the [execution sidecar](../../../examples/synthetic-metadata.source.md)):

```sh
dump2dcm +te synthetic-metadata.dump synthetic-metadata.dcm
dcmdump +P 0010,0020 +P 0018,0060 synthetic-metadata.dcm
```

Both commands ran with exit 0 and no stderr. The exact output is [`../../../examples/dcmtk-dcmdump-output.txt`](../../../examples/dcmtk-dcmdump-output.txt). The generated file is 592 bytes with a DICOM preamble/metaheader; no image pixels, real names, real identifiers or network exchange are involved. It is deliberately **not a complete conformant CT Image or Secondary Capture object**. Dcmdump's successful parsing is not validation; dump2dcm's manual explicitly says semantic errors are not detected.[22][23]

The fixture's Study/Series/SOP Instance UIDs are author-supplied teaching values, not identifiers copied from care. Do not send this incomplete object to a clinical system. Source and output can be used as a static utility-inspection example, not a claimed complete DICOM workflow.

## Other tour destinations and rights boundary

| Resource | Checked source and boundary | Offline fallback |
| --- | --- | --- |
| [dcm4che](https://www.dcm4che.org/) | Official page describes Java DICOM toolkit / utilities; no execution. | Authored toolkit-role card. |
| [dcm4chee](https://github.com/dcm4che/dcm4chee-arc-light) | Repository describes Java EE archive / MPL 1.1; no installation. | Archive-role label, not a screenshot. |
| [Orthanc](https://www.orthanc-server.com/) | Official DICOM-server / REST API page read; no local server. | Server-role card. |
| [Weasis](https://weasis.org/en/index.html) | Official documentation opened read-only; viewer description verified. Root extractor was empty, language page worked. | Viewer-role label. |
| [Horos](https://horosproject.org/) | Official viewer page read; no macOS launch. | Viewer-role label. |
| [Gazelle Test Management](https://connectathon.ihe-catalyst.net/gazelle-documentation/Test-Management/user.html) | Public user manual inspected; registration/test/evidence/monitor features documented; no authenticated UI. | Authored test lifecycle. |
| [Gazelle Proxy](https://connectathon.ihe-catalyst.net/gazelle-documentation/Proxy/user.html) | Public manual lists HTTP/DICOM/HL7V2/SYSLOG/RAW_TCP and configured traffic capture; actual channels require authorized roles. No traffic opened. | Conditional sender→proxy→receiver diagram. |

Software-open-source status does **not** automatically clear website photos, screenshots, logos or example clinical data. This task downloaded no such extra application media; plain named links and authored role labels avoid asserting unverified media licenses. These documentation checks do not certify capabilities or clinical fitness.[37][38][39]

## Rights and evidence maintenance

- Existing CT JPEG: public-domain photograph with source credit; its source note governs historical identification.
- FHIR captures / official R4 example: CC0 specification content, subject to trademark and third-party-IP caveats. Only selected documentation with no third-party coded terms is reproduced.[11]
- openEHR summary / corresponding card: **CC BY-SA 4.0**, not relicensed MIT. The complete model's SNOMED bindings are excluded from that adaptation.[4]
- Author-created synthetic fixture, recorded output and original generic teaching card text may follow the repository's MIT license. This does not relicense third-party facts, standards, marks or media.
- Film uses the official player; RSNA and museum MRI photographs remain link-only. Lecturer-requested IHE photographs, SNOMED guide illustrations and Innolitics UI captures are attributed teaching uses with their reuse limits in adjacent source notes; no open media license is asserted.
- [sources.md](sources.md) preserves numbered research citations and short evidence quotes. It is not a permission grant. Image-sidecar Markdown records capture and reuse boundaries; the synthetic fixture has its own execution sidecar.

## Sources

[1] https://www.youtube.com/watch?v=t-aiKlIc6uk
[3] https://dicom.innolitics.com/ciods/ct-image/ct-image/00180060
[4] https://ckm.openehr.org/ckm/archetypes/1013.1.3574
[5] https://www.ihe-europe.net/sites/default/files/Wp_Connectathon_2020_V00.pdf
[7] https://hl7.org/fhir/R4/patient.html
[8] https://www.hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-patient.html
[9] https://commons.wikimedia.org/wiki/File:Emi1010.jpg
[11] https://hl7.org/fhir/R4/license.html
[12] https://hl7.org/fhir/us/core/STU6.1/Patient-example.html
[13] https://snomedbrowser.org
[14] https://www.snomed.org/get-snomed
[15] https://www.ihe.net/testing/connectathon
[16] https://dicom.innolitics.com/terms
[17] https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.html
[18] https://bioportal.bioontology.org/ontologies/SNOMEDCT?p=classes&conceptid=38341003
[19] https://bioportal.bioontology.org/ontologies/SNOMEDCT
[20] https://www.nlm.nih.gov/research/umls/knowledge_sources/metathesaurus/release/license_agreement_snomed.html
[21] https://www.rsna.org/news/2022/october/ihe-connectathon
[22] https://support.dcmtk.org/docs/dcmdump.html
[23] https://support.dcmtk.org/docs/dump2dcm.html
[24] https://fshschool.org/docs/sushi
[25] https://validator.fhir.org
[26] https://hl7.org/fhir/R4/validation.html
[27] https://fhir.org/guides/registry
[28] https://hl7.org/fhir/R4/patient-example.json.html
[29] https://build.fhir.org/ig/FHIR/ig-guidance/using-templates.html
[30] https://www.ncbi.nlm.nih.gov/medgen/6969
[32] https://www.ibm.com/history/technology-in-healthcare
[33] https://www.healthcareitnews.com/video/electronic-medical-records-system-1961
[35] https://www.dicomstandard.org/dicom-terms-conditions
[37] https://connectathon.ihe-catalyst.net/gazelle-documentation/Test-Management/user.html
[38] https://connectathon.ihe-catalyst.net/gazelle-documentation/Proxy/user.html
[39] https://www.dcm4che.org
[45] https://collection.sciencemuseumgroup.org.uk/objects/co135225/mallard-mri-body-scanner-aberdeen-scotland-1983
[47] https://hl7.org/fhir/R4/patient.profile.json
[48] https://hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-patient.json
[49] https://hl7.org/fhir/us/core/STU6.1/Patient-example.json
[50] https://collection.sciencemuseumgroup.org.uk/objects/co134790/emi-ct-brain-scanner
[56] https://raw.githubusercontent.com/openEHR/CKM-mirror/0b9fb3bb109e34595aec28a5c1298335529a1727/local/archetypes/entry/observation/openEHR-EHR-OBSERVATION.blood_pressure.v2.adl
[57] https://www.rsna.org/about/rsna-terms-of-use
[58] https://dicom.nema.org/medical/dicom/current/output/chtml/part05/sect_7.4.3.html
[59] https://dicom.nema.org/medical/dicom/current/output/chtml/part06/chapter_6.html
