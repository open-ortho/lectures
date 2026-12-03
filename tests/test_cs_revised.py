"""Parallel CS lecture contracts; browser layout and rehearsal remain separate.

The archive digests were recorded from commit 654047d20a4feb637d7a8253628eca40d978389a.
Tests read the published files directly and do not require Git or repository history.
"""
from hashlib import sha256
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

from test_cs_lecture import ORIGINAL_SLIDES, normalized, parsed

ROOT = Path(__file__).resolve().parents[1]
DECK = ROOT / 'slides/2026-12-biomedical-informatics-for-computer-scientists'
ARCHIVE = ROOT / 'slides/2026-cs-club-biomedical-informatics'
ARCHIVE_SHA256 = {
    'index.html': '1d16c72cdc5a7fdc910019b46083696320ffee32f93a2f62fdcf09fd6ecef456',
    'slides/common-infrastructure.html': '042886272c56b05145443961a7a562e62eba68de8b3daea9f4d31ad4e83e4720',
    'slides/dcm4che.html': '9da1af23a85596594284a47c778d768bde0e3457c80c3e17b05bb57431961007',
    'slides/dcmtk.html': 'cc5d2d87a2086c6fb5ea4286f6196a7f02cc94b67959b882144e18e737caf66a',
    'slides/dicom-browsers.html': '9ec3469e3d1e1b357546da34538160d8563f2bfe69f22f19f34210dd3bdc8b9c',
    'slides/dicom-iods-mwl.html': 'b239994a54b5876dbeddf40c18004e81400f75ef957f42cdbe4ea8856c478ba2',
    'slides/dicom-machine-readable.html': '95f436ce877c0c2c9ef30308ab9f3c9540df2590894d04348f6ca706bbde9d1d',
    'slides/dicom.html': '39bab331f6295694d372919fd06f27104ef87cca10a206e8303cdc90bc2be324',
    'slides/fast-heuristics.html': 'f623c119c462bea7bcd448c3230413feaa03a36263f8be64073a558bdcf8a735',
    'slides/fhir-ig.html': 'd0e3105ff01036c80a8988183236c2f77fa74077f781509e7166f8fcd96eaca9',
    'slides/fhir.html': '6898e3ae5ecde723486594b955a1eaaf24624855d080e9a4b52a343dd1189a93',
    'slides/hl7v2.html': 'b00c56e1b8f6c6875ff54a808f358c7583b7729588d7dcb04115edfeeef7c955',
    'slides/hl7v3.html': 'd55d35ff11f16717c80f25372013f26f9a26273b2fa9973bc62f6ce9f562f8cf',
    'slides/names-are-messy.html': '2cb29e5888c517e64bff780c638c1589bd0c7cc02e488fe59fa82eb24bc1db85',
    'slides/openehr.html': '852c991105cad6d93d766ad99d5222bde3274f042f32c92da793fe18e5cad812',
    'slides/problems.html': 'c4e52b15cb097f7934333b849ba4db253f18fda3cec9440c011944e073cdaf67',
    'slides/prototype-tools.html': '00cc2365c917763e483276e756731e234d7e1219f3825806b28f07d9654dbc29',
    'slides/resources.html': '124cc5fa72b3509f1ec657df1b8b0a486b0c781ede77dbeca7785215a3ed5f2c',
    'slides/snomed.html': '210f317fb186bb988c7d1646b2d4f501943075aebb32f3a0a7fc7ac05ca29f55',
    'slides/title.html': '3e1470934f0aee98bbb15fa313f3a59da813f05f4071d4c9062d19ef2eb729f6',
    'slides/wasted-resources.html': '8c5e373eb1de8b2d9ceabdacc5a86b4d0c9687f4c944120a353525fe5a42e965',
    'slides/weasis-horos.html': 'c427b93a21700a0154ecb642ab3b802872ec52b7fe8320708d75335c8dc93119',
    'url_qrcode.svg': '94ac80b5cd7bd29b3ccd42b235d21385eb7e374f9843ff2a9b81938647453001',
}


class ArchivedCSLecture(unittest.TestCase):
    def test_original_deck_files_keep_their_baseline_bytes(self):
        self.assertEqual(len(ARCHIVE_SHA256), 23)
        for name, digest in ARCHIVE_SHA256.items():
            with self.subTest(file=name):
                source = ARCHIVE / name
                self.assertTrue(source.is_file(), f'Missing archived file: {name}')
                self.assertEqual(sha256(source.read_bytes()).hexdigest(), digest)

    def test_original_manifest_has_only_the_original_twenty_one_slides(self):
        references = [node.attrs['data-external-replace']
                      for node in parsed(ARCHIVE / 'index.html').all('section')
                      if 'data-external-replace' in node.attrs]
        expected = [f'slides/{name}.html' for name in ORIGINAL_SLIDES]
        self.assertEqual(references, expected)
        self.assertEqual({source.relative_to(ARCHIVE).as_posix()
                          for source in (ARCHIVE / 'slides').glob('*.html')}, set(expected))

    def test_cs_catalog_distinguishes_the_frozen_archive_from_the_new_lecture(self):
        catalog = parsed(ROOT / 'index.html')
        archive_url = 'slides/2026-cs-club-biomedical-informatics/index.html'
        rows = [row for row in catalog.all('tr')
                if any(node.attrs.get('href') == archive_url for node in row.all('a'))]
        self.assertEqual(len(rows), 1)
        self.assertEqual([(normalized(node), node.attrs.get('href'))
                          for node in rows[0].all('a')], [
            ('Biomedical Informatics for Developers — CS Club archive', archive_url),
        ])
        self.assertRegex(normalized(list(rows[0].all('td'))[-1]), r'(?i)archive|preserv')
        self.assertEqual(normalized(next(parsed(ARCHIVE / 'slides/title.html').all('h2'))),
                         'Biomedical Informatics for Developers')


class RevisedCSLecture(unittest.TestCase):
    def references(self):
        entry = DECK / 'index.html'
        self.assertTrue(entry.is_file(), 'Create the new CS deck without replacing the archive')
        references = [node.attrs['data-external-replace']
                      for node in parsed(entry).all('section')
                      if 'data-external-replace' in node.attrs]
        self.assertEqual(len(references), 37)
        self.assertEqual(len(set(references)), 37)
        return references

    def document(self, reference):
        source = DECK / reference
        self.assertTrue(source.is_file(), f'Missing implemented slide: {reference}')
        return parsed(source)

    def test_parallel_deck_loads_thirty_seven_distinct_local_slides(self):
        references = self.references()
        for reference in references:
            with self.subTest(reference=reference):
                source = DECK / reference
                self.assertTrue(source.resolve().is_relative_to(DECK.resolve()))
                self.assertTrue(source.is_file(), reference)
        self.assertEqual({source.resolve() for source in (DECK / 'slides').glob('*.html')},
                         {(DECK / reference).resolve() for reference in references})

    def test_imaging_history_explains_shared_equipment_and_explicit_backward_step(self):
        document = self.document('slides/early-imaging.html')
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        for phrase in ('$350,000 to $400,000', 'two million in 2021 dollars',
                       'separate scanner for every department',
                       'Sharing the scanner meant coordinating examinations.',
                       'Sharing its output meant getting images',
                       'And if you think that was early', 'Let’s go back another decade.'):
            self.assertIn(phrase, speech)
        self.assertNotIn('The equipment and need came first', speech)
        self.assertNotIn('clinical data exchange started', speech)

    def test_naming_slide_distinguishes_usage_from_professional_ownership(self):
        document = self.document('slides/two-specialties.html')
        visible = normalized(document, True)
        for term in ('Clinical informatics', 'Medical informatics', 'Health IT',
                     'Biomedical informatics', 'Health informatics',
                     'Providers / doctors', 'Vendors / technical teams'):
            self.assertIn(term, visible)
        self.assertIn('Venn diagram', next(document.all('svg')).attrs.get('aria-label', ''))
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        self.assertIn('Formal definitions describe areas of work, not who owns them.', speech)
        self.assertIn('colloquially', speech)
        self.assertIn('do you mean the providers and doctors, or the vendors and technical teams?', speech)

    def test_dicom_slide_separates_object_definitions_from_network_operations(self):
        document = self.document('slides/dicom-context.html')
        rows = {node.attrs.get('aria-label'): normalized(node, True)
                for node in document.all('div') if 'aria-label' in node.attrs}
        self.assertIn('DICOM information object definitions', rows)
        self.assertIn('DICOM network services and DIMSE operations', rows)
        objects = rows['DICOM information object definitions']
        for term in ('CT Image IOD', 'MR Image IOD', 'Basic Text SR IOD'):
            self.assertIn(term, objects)
        operations = rows['DICOM network services and DIMSE operations']
        for term in ('C-STORE', 'C-FIND', 'C-MOVE / C-GET', 'Modality worklist'):
            self.assertIn(term, operations)
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        for phrase in ('Information Object Definition', 'instance contains actual values',
                       'Service-Object Pair', 'CT Image Storage',
                       'not the whole file wrapper', 'C-FIND returns matching attributes'):
            self.assertIn(phrase, speech)
        self.assertIn('Patient and study information are included in these objects', speech)

    def test_clinical_exchange_compares_data_models_and_shows_other_options(self):
        document = self.document('slides/clinical-exchange.html')
        visible = normalized(document, True)
        for term in ('Message → segments → fields', 'Identifiable, linked resources',
                     'HL7 v3', 'CDA / C-CDA', 'IHE XDS.b / XCA',
                     'Transition and coexistence—not a static domain'):
            self.assertIn(term, visible)
        self.assertNotIn('Source', visible)
        self.assertNotIn('Receiver', visible)
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        for phrase in ('two examples, not the whole landscape',
                       'Both have senders and receivers',
                       'v2 also supports queries', 'FHIR also supports messaging and documents',
                       'segments are reusable parts of a message',
                       'resources can have their own identities',
                       'not a simple replacement chain'):
            self.assertIn(phrase, speech)

    def test_standards_evolution_uses_lecturers_dental_change_proposal(self):
        document = self.document('slides/standards-evolve.html')
        visible = normalized(document, True)
        self.assertIn('CP-1570', visible)
        self.assertIn('Dental photo context', visible)
        self.assertNotIn('CP-1233', normalized(document))
        self.assertTrue(any(node.attrs.get('href') ==
                            'https://dicom.nema.org/medical/dicom/final/'
                            'cp1570_ft_add_dental_acquisition_attributes_into_VL_IOD.pdf'
                            for node in document.all('a')))
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        for phrase in ('co-authored with Andrew Casertano', 'Acquisition Context Module',
                       'coded context', 'private tags'):
            self.assertIn(phrase, speech)

    def test_standards_evolution_links_clunie_index_at_the_example(self):
        document = self.document('slides/standards-evolve.html')
        links = [node for node in document.all('a') if node.attrs.get('href') ==
                 'https://www.dclunie.com/dicom-status/status.html#CP1570']
        self.assertTrue(links)
        self.assertIn('David Clunie', normalized(links[0]))
        self.assertIn('CP history', normalized(document, True))
        actions = ' '.join(normalized(node) for node in document.all('p')
                           if 'pn-action' in node.attrs.get('class', '').split())
        self.assertIn('CP-1570', actions)

    def test_utf8_comparison_belongs_with_implementation_scope(self):
        evolution = self.document('slides/standards-evolve.html')
        self.assertNotIn('UTF-8', normalized(evolution))
        document = self.document('slides/implementation-scope.html')
        visible = normalized(document, True)
        cards = [node for node in document.all('div')
                 if 'cs-card' in node.attrs.get('class', '').split()]
        self.assertIn('Selected capabilities', normalized(cards[0], True))
        self.assertIn('General UTF-8 decoder', normalized(cards[1], True))
        self.assertIn('Implement the complete decoding contract', normalized(cards[1], True))
        for phrase in ('General UTF-8 decoder', '1–4-byte sequences',
                       'Continuation bytes + range rules',
                       'Detect invalid / truncated input', 'Selected capabilities'):
            self.assertIn(phrase, visible)
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        for phrase in ('cannot omit valid sequence types', 'overlong encodings',
                       'surrogate code points', 'U+10FFFF',
                       'not implementing every Unicode text-processing feature',
                       'all applicable requirements within that role'):
            self.assertIn(phrase, speech)

    def test_shared_services_adds_familiar_server_names(self):
        document = self.document('slides/shared-services.html')
        labels = [normalized(node) for node in document.all('text')]
        for label in ('DICOM PACS', 'Image server', 'FHIR Server', 'Clinical-data', 'server'):
            self.assertIn(label, labels)

    def test_dicom_browser_shows_clickable_capture_and_machine_readable_source(self):
        document = self.document('slides/dicom-browser.html')
        captures = [node for node in document.all('img') if node.attrs.get('src') ==
                    '/lectures/assets/img/innolitics-dicom-browser-rows.png']
        self.assertEqual(len(captures), 1)
        self.assertTrue(captures[0].attrs.get('alt'))
        self.assertTrue(any(captures[0] in link.children and link.attrs.get('href') ==
                            'https://dicom.innolitics.com/ciods/ct-image/image-pixel/00280010'
                            for link in document.all('a')))
        self.assertTrue((ROOT / 'assets/img/innolitics-dicom-browser-rows.png').is_file())
        visible = normalized(document, True)
        for label in ('PDF', 'HTML', 'DOCX', 'DocBook XML', 'Innolitics'):
            self.assertIn(label, visible)
        self.assertNotIn('Authored guide cards', visible)
        self.assertFalse(list(document.all('iframe')))
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        self.assertIn('DocBook XML', speech)
        self.assertIn('parses the HTML into JSON', speech)

    def test_openehr_tour_shows_template_tools_and_repository_workflow(self):
        document = self.document('slides/openehr-tools.html')
        images = list(document.all('img'))
        self.assertGreaterEqual(len(images), 2)
        for image in images:
            self.assertTrue(image.attrs.get('alt'))
            self.assertTrue(any(image in link.children for link in document.all('a')))
        visible = normalized(document, True)
        for term in ('Archetype Designer', 'OPT', 'EHRbase', 'REST', 'AQL',
                     'Medical data types', 'Reuse constraints'):
            self.assertIn(term, visible)
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        for phrase in ('not physical database tables', 'AI coding assistant',
                       'not invent them from a prompt', 'review the template',
                       'Operational Template', 'validate'):
            self.assertIn(phrase, speech)
        self.assertTrue(any(node.attrs.get('href') ==
                            'https://docs.ehrbase.org/docs/EHRbase/openEHR-Introduction/Load-Data'
                            for node in document.all('a')))

    def test_terminology_tour_shows_browser_and_reserves_later_hurdles(self):
        document = self.document('slides/terminology-browser.html')
        self.assertGreaterEqual(len(list(document.all('img'))), 2)
        visible = normalized(document, True)
        for label in ('Search', 'Concept Details', 'Taxonomy'):
            self.assertIn(label, visible)
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        for phrase in ('Systematized Nomenclature of Medicine', 'Clinical Terms',
                       'SNOMED International', 'England', 'not run by one country'):
            self.assertIn(phrase, speech)
        for phrase in ('patient ID', 'translation', 'synchronization', 'mapping automatic',
                       'Challenges'):
            self.assertNotIn(phrase, speech)
        directions = ' '.join(normalized(node) for node in document.all('p')
                              if 'pn-action' in node.attrs.get('class', '').split())
        for phrase in ('Hold back', 'patient-ID', 'translation', 'synchronization'):
            self.assertIn(phrase, directions)

    def test_fhir_tour_compares_real_base_and_profile_captures(self):
        document = self.document('slides/fhir-tools.html')
        images = [node.attrs.get('src', '') for node in document.all('img')]
        for name in ('fhir-patient-base-identifier.png',
                     'fhir-patient-us-core-identifier.png', 'fhir-patient-examples-formats.png'):
            self.assertTrue(any(source.endswith(name) for source in images))
        visible = normalized(document, True)
        for term in ('Differential', 'Snapshot', 'XML', 'JSON', 'Turtle',
                     'SUSHI', 'IG Publisher', '0..*', '1..*'):
            self.assertIn(term, visible)
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        self.assertIn('Differential shows the changes', speech)
        self.assertIn('Snapshot shows the full resulting structure', speech)
        self.assertIn('serializations, not programming languages', speech)

    def test_imaging_toolkits_show_source_and_license_links(self):
        document = self.document('slides/imaging-toolkits.html')
        visible = normalized(document, True)
        for slug in ('DCMTK/dcmtk', 'dcm4che/dcm4che'):
            self.assertIn(slug, visible)
            self.assertTrue(any(node.attrs.get('href') == 'https://github.com/' + slug
                                for node in document.all('a')))
        for label in ('BSD-style', 'MPL 1.1'):
            self.assertIn(label, visible)

    def test_challenges_bridge_reuses_service_labels_and_introduces_new_problems(self):
        document = self.document('slides/beyond-transport.html')
        original = self.document('slides/shared-services.html')
        self.assertEqual([normalized(node) for node in document.all('text')],
                         [normalized(node) for node in original.all('text')])
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        for phrase in ('So that seems to have covered everything, right?',
                       'model data', 'standardize it', 'implement it', 'test it',
                       'interoperability world', 'different set of problems',
                       'build upon', 'Let me give you some examples.',
                       'Suppose the services exchange information successfully.'):
            self.assertIn(phrase, speech)
        self.assertLess(speech.index('Let me give you some examples.'),
                        speech.index('Suppose the services'))

    def test_identity_readings_and_service_diagram_follow_their_examples(self):
        references = self.references()
        identity = references.index('slides/patient-identity.html')
        self.assertEqual(references[identity:identity + 4], [
            'slides/patient-identity.html', 'slides/patient-matching-research.html',
            'slides/clinical-meaning.html', 'slides/identity-and-terminology-services.html',
        ])
        readings = self.document('slides/patient-matching-research.html')
        links = [node for node in readings.all('a')
                 if node.attrs.get('href', '').startswith('https://doi.org/')]
        self.assertGreaterEqual(len(links), 5)
        self.assertLessEqual(len(links), 10)
        self.assertEqual(len({node.attrs['href'] for node in links}), len(links))
        for link in links:
            self.assertIn(link.attrs['href'].removeprefix('https://doi.org/'), normalized(link))
        self.assertTrue(any(normalized(node) == '…' for node in readings.all('p')))
        diagram = self.document('slides/identity-and-terminology-services.html')
        labels = [normalized(node) for node in diagram.all('text')]
        for label in ('EHR', 'Laboratory system', 'Imaging system', 'PIX manager',
                      'Terminology service'):
            self.assertIn(label, labels)
        visible = normalized(diagram, True)
        self.assertIn('Between institutions—and between departments within one institution.', visible)
        speech = ' '.join(normalized(node) for node in diagram.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        self.assertIn('PIX does not translate clinical codes', speech)
        self.assertIn('no suitable mapping', speech)

    def test_connectathon_photographs_follow_the_lan_party_slide(self):
        references = self.references()
        position = references.index('slides/connectathons.html')
        self.assertEqual(references[position + 1], 'slides/connectathon-photographs.html')
        document = self.document('slides/connectathon-photographs.html')
        images = list(document.all('img'))
        self.assertGreaterEqual(len({node.attrs.get('src') for node in images}), 2)
        self.assertTrue(all(node.attrs.get('alt') for node in images))
        visible = normalized(document, True)
        self.assertIn('Rennes', visible)
        self.assertIn('2019', visible)
        self.assertIn('stays at the Connectathon', visible)
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        self.assertIn('sales pitch', speech)
        self.assertIn('trade secrets', speech)
        self.assertIn('permission to disclose', speech)
        self.assertIn('I have not found another setting', speech)

    def test_shared_images_and_lecture_references_use_repository_locations(self):
        self.assertFalse((ROOT / 'assets/cs-informatics').exists())
        image_dir = ROOT / 'assets/img'
        for reference in self.references():
            for image in self.document(reference).all('img'):
                source = image.attrs.get('src', '')
                if source.startswith('/lectures/'):
                    self.assertTrue(source.startswith('/lectures/assets/img/') or
                                    source == '/lectures/slides/2026-12-biomedical-informatics-for-computer-scientists/url_qrcode.svg', source)
                    self.assertTrue((ROOT / source.removeprefix('/lectures/')).is_file())
        for name in ('innolitics-dicom-browser-rows.source.md',
                     'openehr-designer-screenshots.source.md',
                     'snomed-browser-screenshots.source.md', 'fhir-comparison.source.md',
                     'connectathon-photographs.source.md'):
            self.assertTrue((image_dir / name).is_file())
        self.assertFalse((ROOT / 'assets/docs').exists())
        self.assertTrue((image_dir / 'IHE-Connectathon-2022-A.source.md').is_file())
        self.assertTrue((DECK / 'slides/early-records.source.md').is_file())
        self.assertTrue((ROOT / 'assets/examples/README.md').is_file())
        self.assertFalse(list(DECK.rglob('*.json')))
        self.assertTrue((ROOT / 'assets/examples/synthetic-metadata.source.md').is_file())
        self.assertTrue((ROOT / 'assets/examples/synthetic-metadata.dcm').is_file())
        for redundant in ('examples', 'design/references', 'archival-film.html'):
            self.assertFalse((DECK / redundant).exists(), redundant)

    def test_resource_map_marks_examples_and_prompts_ai_questioning(self):
        document = self.document('slides/resource-map.html')
        cards = [node for node in document.all('div')
                 if 'cs-card' in node.attrs.get('class', '').split()]
        self.assertEqual(len(cards), 6)
        for card in cards:
            self.assertTrue(normalized(card).endswith('…'))
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        self.assertIn('question the AI', speech)
        self.assertIn('If you do not know these resources exist', speech)
        self.assertIn('may not offer them', speech)
        self.assertIn('only a few examples', speech)

    def test_history_notes_name_doctor_braunstein_and_explain_mycin(self):
        document = self.document('slides/early-records.html')
        speech = ' '.join(normalized(node) for node in document.all('p')
                          if 'pn-say' in node.attrs.get('class', '').split())
        self.assertIn("Dr. Mark Braunstein's Georgia Tech course", speech)
        self.assertIn('Dr. Braunstein also recalls', speech)
        self.assertIn('As Braunstein explains in his own lessons', speech)
        self.assertIn('MYCIN was an experimental, rule-based expert system', speech)
        self.assertIn('choose antimicrobial treatment for bacterial infections', speech)
        self.assertIn('MYCIN is a name, not an acronym', speech)
        self.assertIn('antibiotic names ending in -mycin', speech)

    def test_history_clip_is_embedded_with_manual_playback_and_bounded_excerpt(self):
        document = self.document('slides/early-records.html')
        players = list(document.all('iframe'))
        self.assertEqual(len(players), 1, 'Play the film in the slide, not a separate tab')
        player = players[0]
        source = urlsplit(player.attrs.get('data-src') or player.attrs.get('src', ''))
        self.assertEqual(source.netloc, 'www.youtube.com')
        self.assertEqual(source.path, '/embed/t-aiKlIc6uk')
        self.assertEqual(dict(item.split('=', 1) for item in source.query.split('&')), {
            'start': '0', 'end': '45', 'rel': '0', 'enablejsapi': '1',
        })
        self.assertTrue(player.attrs.get('title'))
        self.assertEqual(player.attrs.get('referrerpolicy'), 'strict-origin-when-cross-origin')
        self.assertIn('allowfullscreen', player.attrs)
        self.assertNotIn('data-autoplay', player.attrs)
        self.assertFalse(any('hospital-computing-video-preview' in node.attrs.get('src', '')
                             for node in document.all('img')))
        directions = ' '.join(normalized(node) for node in document.all('p')
                              if 'pn-remain-silent' in node.attrs.get('class', '').split())
        self.assertIn('Click Play in the embedded player', directions)
        self.assertIn('timeline', directions)

    def test_slide_starts_and_allowances_match_the_plan_and_total_sixty_one_minutes(self):
        plan = (DECK / 'design/D-slides.md').read_text()
        rows = [[cell.strip() for cell in re.split(r'(?<!\\)\|', line.strip('|'))]
                for line in plan.splitlines() if re.match(r'^\| \d+ \|', line)]
        references = self.references()
        self.assertEqual(len(rows), len(references))
        expected_start = 0
        durations = []
        for number, (row, reference) in enumerate(zip(rows, references, strict=True), 1):
            allowance = re.search(r'planned allowance (\d+) seconds', row[-1])
            self.assertIsNotNone(allowance, f'Missing planned allowance in row {number}')
            planned_duration = int(allowance[1])
            start = ('Pre-start' if number == 1 else
                     f'{expected_start // 60:02d}:{expected_start % 60:02d}')
            expected_start += planned_duration
            with self.subTest(slide=number, reference=reference):
                sections = list(self.document(reference).all('section'))
                self.assertEqual(len(sections), 1)
                section = sections[0]
                self.assertEqual(int(row[0]), number)
                self.assertEqual(row[1], start)
                self.assertEqual(section.attrs.get('data-start'), start)
                self.assertEqual(section.attrs.get('data-role'), row[2])
                value = section.attrs.get('data-duration', '')
                self.assertRegex(value, r'^\d+$')
                duration = int(value)
                durations.append(duration)
                self.assertEqual(duration, planned_duration)
                if number == 1:
                    self.assertEqual(duration, 0)
                else:
                    self.assertGreater(duration, 0)
        self.assertEqual(expected_start, 3660)
        self.assertEqual(sum(durations), 3660)

    def test_every_slide_has_styled_read_aloud_notes_and_separate_actions(self):
        references = self.references()
        action_classes = {'pn-pause', 'pn-point', 'pn-next-fragment', 'pn-next-slide',
                          'pn-remain-silent', 'pn-questions', 'pn-action'}
        for number, reference in enumerate(references, 1):
            with self.subTest(slide=number, reference=reference):
                document = self.document(reference)
                notes = [node for node in document.all('aside')
                         if 'notes' in node.attrs.get('class', '').split()]
                self.assertEqual(len(notes), 1)
                note = notes[0]
                styles = [node.attrs.get('href') for node in note.all('link')
                          if node.attrs.get('rel') == 'stylesheet']
                self.assertEqual(styles, ['/lectures/assets/css/presenter-notes.css'])
                self.assertFalse(any('style' in node.attrs for node in note.all()))
                children = [node for node in note.children if hasattr(node, 'tag')]
                metadata = [node for node in children
                            if 'pn-meta' in node.attrs.get('class', '').split()]
                self.assertEqual(len(metadata), 1)
                start = next(document.all('section')).attrs.get('data-start', '')
                self.assertTrue(start)
                self.assertIn(start, normalized(metadata[0]))
                speech = [node for node in children
                          if 'pn-say' in node.attrs.get('class', '').split()]
                self.assertEqual(bool(speech), number != 1)
                for cue in speech:
                    self.assertEqual(cue.tag, 'p')
                    self.assertTrue(normalized(cue))
                    self.assertFalse(any(name in action_classes
                                         for name in cue.attrs.get('class', '').split()))
                actions = [node for node in children
                           if action_classes.intersection(node.attrs.get('class', '').split())]
                self.assertTrue(actions, 'Include silent presenter directions')
                if number == 1:
                    self.assertTrue(any('pn-remain-silent' in node.attrs.get('class', '').split()
                                        for node in actions))
                references_block = [node for node in children
                                    if 'pn-reference' in node.attrs.get('class', '').split()]
                self.assertEqual(len(references_block), 1)
                self.assertEqual(references_block[0].tag, 'details')
                self.assertNotIn('open', references_block[0].attrs)
                summaries = list(references_block[0].all('summary'))
                self.assertEqual(len(summaries), 1)
                self.assertTrue(normalized(summaries[0]) or summaries[0].attrs.get('aria-label'))
                fragment_cues = [node for node in actions
                                 if 'pn-next-fragment' in node.attrs.get('class', '').split()]
                note_nodes = {id(node) for node in note.all()}
                fragments = [node for node in document.all()
                             if id(node) not in note_nodes
                             and 'fragment' in node.attrs.get('class', '').split()]
                self.assertEqual(len(fragment_cues), len(fragments))
                transitions = [node for node in actions
                               if {'pn-next-slide', 'pn-questions'}.intersection(
                                   node.attrs.get('class', '').split())]
                self.assertEqual(len(transitions), 1)
                self.assertIn('pn-questions' if number == len(references) else 'pn-next-slide',
                              transitions[0].attrs.get('class', '').split())
                if number not in (1, len(references)):
                    self.assertEqual(transitions[0].text(), '')
                for cue in [*speech, *actions]:
                    self.assertNotRegex(normalized(cue),
                                        r'^\[|^(?:SAY|PAUSE|POINT|NEXT SLIDE|NEXT FRAGMENT|QUESTIONS):')

    def test_outline_follows_identity_before_hook_and_exact_approved_message(self):
        references = self.references()
        outline = self.document(references[1])
        visible = normalized(outline, True)
        labels = ('A brief history', 'Standards', 'Existing software and tools',
                  'Challenges', 'Collaboration')
        offsets = []
        for label in labels:
            self.assertIn(label, visible)
            offsets.append(visible.index(label))
        self.assertEqual(offsets, sorted(offsets))
        outline_notes = normalized(next(outline.all('aside')))
        self.assertIn("I've broken this lecture into four sections: standards, existing software "
                      'and tools, challenges, and collaboration.', outline_notes)
        self.assertIn("Here's a question for you.", outline_notes)
        self.assertNotIn('what do people want from a powerful new technology?', outline_notes)
        hook = self.document(references[2])
        self.assertIn('What did people want to do with computers when they first became available?',
                      normalized(hook, True))
        fragments = [node for node in hook.all()
                     if 'fragment' in node.attrs.get('class', '').split()]
        self.assertEqual([re.sub(r'\W', '', normalized(node)) for node in fragments],
                         ['Powerwar', 'Sensationsadultcontent', 'Healthmedicine'])
        message = self.document(references[3])
        expected = ('Clinical informatics is a rich, interconnected ecosystem built over decades: '
                    'standards and tools you can build on, challenging problems still worth '
                    'solving, and a collaborative community where people put their computing '
                    'skills together to improve healthcare—and enjoy doing it.')
        self.assertEqual(normalized(message, True), expected)
        review = normalized(self.document(references[-3]), True).casefold()
        for label in ('history', 'standards', 'tools', 'challenges', 'collaboration'):
            self.assertIn(label, review)

    def test_invitation_precedes_shared_closing_without_copying_closing_markup(self):
        references = self.references()
        invitation = self.document(references[-2])
        visible = normalized(invitation, True)
        self.assertRegex(visible, r'Interested\?\s*Learn and apply these skills with us\.')
        self.assertIn('We currently have a few projects you can get involved in.', visible)
        self.assertIn(('afm@case.edu', 'mailto:afm@case.edu'),
                      [(normalized(node), node.attrs.get('href')) for node in invitation.all('a')])
        close = self.document(references[-1])
        external = [node.attrs['data-external'] for node in close.all()
                    if 'data-external' in node.attrs]
        self.assertEqual(len(external), 1)
        parts = urlsplit(external[0])
        self.assertFalse(parts.scheme or parts.netloc)
        target = (ROOT / unquote(parts.path).removeprefix('/lectures/')
                  if parts.path.startswith('/lectures/') else
                  (DECK / references[-1]).parent / unquote(parts.path))
        self.assertEqual(target.resolve(),
                         (ROOT / 'slides/orthodontic-informatics/open-ortho-org.html').resolve())
        self.assertEqual([selector.strip() for selector in parts.fragment.split(',')], ['h2', 'img'])
        note_nodes = {id(node) for note in close.all('aside')
                      if 'notes' in note.attrs.get('class', '').split() for node in note.all()}
        self.assertFalse(any(id(node) not in note_nodes for node in close.all('img')))
        self.assertFalse(any(id(node) not in note_nodes for node in close.all('h2')))


if __name__ == '__main__':
    unittest.main()
