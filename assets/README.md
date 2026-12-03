# Shared lecture assets

Organize reusable assets by type, not by lecture, event or task. Use descriptive
filenames so another deck can reference the same file without copying it.

| Folder | Contents |
| --- | --- |
| [`img/`](img/) | Photographs, screenshots, illustrations and image-source Markdown sidecars. |
| [`css/`](css/) | Shared catalog, event and presenter-note stylesheets. |
| [`diagrams/`](diagrams/) | Editable Mermaid diagram sources. |
| `generated/diagrams/` | SVG output from `make diagrams`; do not hand-edit generated files. |
| [`examples/`](examples/) | Reusable synthetic sample data, textual inputs and recorded utility output, with provenance and execution sidecars. |

Slide HTML, deck-specific styles, manifests and design documents stay with their
deck under `slides/`. Each deck's generated `url_qrcode.svg` stays beside its
`index.html`, following `make qrcodes`.

Use absolute `/lectures/assets/...` paths in slides and document-relative links in
Markdown. Keep capture versions, credits, reuse terms and limitations in sidecar
Markdown near the asset. Keep lecture-specific actions, spoken scripts and
unavailable-media contingencies in the relevant slide's presenter notes, not in
a parallel fallback document. A linked external resource can have a source note
beside the slide that consumes it when no local media file exists.
A shared location or repository license does not override
third-party rights. Do not commit credentials, real patient data, transient
research state or duplicate player/reference pages without an active consumer.
