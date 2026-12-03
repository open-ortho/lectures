# Synthetic DICOM metadata example

Files: [synthetic-metadata.dump](synthetic-metadata.dump),
[synthetic-metadata.dcm](synthetic-metadata.dcm), and
[recorded stdout](dcmtk-dcmdump-output.txt).

These are author-created lecture fixtures, not real patient records. The dataset
has no pixels and is not a complete conformant CT Image or Secondary Capture
object. Parsing success does not establish DICOM object conformance.

## Recorded execution

DCMTK 3.6.9 was used locally. From this directory:

```sh
dump2dcm +te synthetic-metadata.dump synthetic-metadata.dcm
dcmdump +P 0010,0020 +P 0018,0060 synthetic-metadata.dcm
```

Both commands exited zero with no stderr in the recorded run. The saved stdout
contains PatientID `LECTURE-NO-PATIENT` and KVP `120`. This is a supplementary
fixture, not the distinct inline Rows/Columns illustration on the toolkit slide.
No network exchange or patient data was used.

Sources: [dump2dcm](https://support.dcmtk.org/docs/dump2dcm.html) and
[dcmdump](https://support.dcmtk.org/docs/dcmdump.html). The fixture and recorded
output are author-created repository material; the DCMTK software itself has
[OFFIS/component-specific license notices](https://github.com/DCMTK/dcmtk/blob/master/COPYRIGHT).
