# FHIR Patient comparison captures

Slide 19 displays browser-rendered crops from HL7's fixed teaching editions, captured on 2026-12-02. These are specification tables, not patient records or authored reproductions.

| File | Source and selection |
| --- | --- |
| `fhir-patient-base-identifier.png` | [FHIR R4 Patient, 4.0.1](https://hl7.org/fhir/R4/patient.html#Patient.identifier). Three complete rows beginning with identifier. |
| `fhir-patient-us-core-identifier.png` | [US Core Patient, 6.1.0](https://hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-patient.html#tabs-diff). Differential Table: identifier and its system/value children. |
| `fhir-patient-examples-formats.png` | [R4 Patient Examples](https://hl7.org/fhir/R4/patient-examples.html). Header and first two example rows, including XML/JSON/Turtle links. |
| `fhir-r4-patient-structure.png` | [FHIR R4 Patient, 4.0.1](https://hl7.org/fhir/R4/patient.html). Full 1440 × 1000 structure-table reference capture. |
| `fhir-us-core-patient-6.1.png` | [US Core Patient, 6.1.0](https://hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-patient.html). Full 1440 × 1000 header/mandatory-elements reference capture. |

The comparison crops retain element names, flags, cardinalities and types. Description columns and surrounding rows are outside the crop; no text was replaced. The three displayed comparison crops used a 1440 × 1000 viewport with a device scale factor of two; the two full reference captures are 1440 × 1000 pixels. Captions supply release identities because page headers are outside the crops. Click each image to inspect its original page.

The selected contrast is identifier `0..*` in base Patient versus `1..*` in US Core, with system and value each `1..1` within US Core's identifier. These are selected constraints, not a complete conformant example. Differential describes the profile's changes; Snapshot includes the full resulting structure. Must Support imposes guide-defined implementation obligations and is not synonymous with mandatory presence.

HL7's [FHIR license statement](https://hl7.org/fhir/R4/license.html) places specification content under CC0 while retaining trademark and third-party-IP qualifications. Credit: Health Level Seven International, HL7® FHIR®. No endorsement is implied. The selected crops omit third-party terminology tables.

## Linked tools and source licenses

- [SUSHI](https://fshschool.org/docs/sushi/) compiles FHIR Shorthand into FHIR artifacts.
- [HL7/fhir-ig-publisher](https://github.com/HL7/fhir-ig-publisher) generates an implementation guide from inputs; it is not itself an authoring environment.
- [FHIR/auto-ig-builder](https://github.com/FHIR/auto-ig-builder) documents automatic CI builds for configured public GitHub guide repositories. It orchestrates rebuilds; it is not a mandatory downstream conversion stage after Publisher.
- Slide 20 links [DCMTK/dcmtk](https://github.com/DCMTK/dcmtk) and its [COPYRIGHT](https://github.com/DCMTK/dcmtk/blob/master/COPYRIGHT), whose general terms are BSD-style with additional component notices, and [dcm4che/dcm4che](https://github.com/dcm4che/dcm4che) and its [MPL 1.1 license](https://github.com/dcm4che/dcm4che/blob/master/LICENSE.txt). Source availability does not remove license obligations or establish clinical fitness.

No guide build, validator run, application installation or public-server write was performed for this revision.
