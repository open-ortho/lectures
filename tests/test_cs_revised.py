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
DECK = ROOT / 'slides/biomedical-informatics-for-computer-scientists'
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
        self.assertEqual(len(references), 34)
        self.assertEqual(len(set(references)), 34)
        return references

    def document(self, reference):
        source = DECK / reference
        self.assertTrue(source.is_file(), f'Missing implemented slide: {reference}')
        return parsed(source)

    def test_parallel_deck_loads_thirty_four_distinct_local_slides(self):
        references = self.references()
        for reference in references:
            with self.subTest(reference=reference):
                source = DECK / reference
                self.assertTrue(source.resolve().is_relative_to(DECK.resolve()))
                self.assertTrue(source.is_file(), reference)
        self.assertEqual({source.resolve() for source in (DECK / 'slides').glob('*.html')},
                         {(DECK / reference).resolve() for reference in references})

    def test_slide_starts_and_allowances_match_the_plan_and_total_one_hour(self):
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
        self.assertEqual(expected_start, 3600)
        self.assertEqual(sum(durations), 3600)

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
        hook = self.document(references[2])
        self.assertIn('What did people want to do with computers when they first became available?',
                      normalized(hook, True))
        fragments = [node for node in hook.all()
                     if 'fragment' in node.attrs.get('class', '').split()]
        self.assertEqual([re.sub(r'\W', '', normalized(node)) for node in fragments],
                         ['Powerwar', 'Sensationsporn', 'Healthmedicine'])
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
