"""Revised M1 deck contracts; rendering and rehearsal are separate checks."""
from pathlib import Path
from html import unescape
import re
import unittest
from urllib.parse import unquote, urlsplit

from test_cs_lecture import Document, normalized, parsed


ROOT = Path(__file__).resolve().parents[1]
DECK = ROOT / 'slides/orthodontic-informatics/module1/revised'


class RevisedModule1(unittest.TestCase):
    def test_parallel_deck_loads_all_planned_slides(self):
        entry = DECK / 'index.html'
        self.assertTrue(entry.is_file(), 'Create the parallel deck without replacing M1')
        references = [node.attrs['data-external-replace']
                      for node in parsed(entry).all('section')
                      if 'data-external-replace' in node.attrs]
        self.assertEqual(len(references), 32)
        for reference in references:
            with self.subTest(reference=reference):
                self.assertTrue((DECK / reference).is_file())

    def test_most_used_tool_question_immediately_precedes_the_paradox(self):
        references = [node.attrs['data-external-replace']
                      for node in parsed(DECK / 'index.html').all('section')
                      if 'data-external-replace' in node.attrs]
        paradox = references.index('slides/clinical-informatics-paradox.html')
        self.assertEqual(references[paradox - 1], 'slides/most-used-tool.html')
        question = parsed(DECK / references[paradox - 1])
        self.assertIn('What is arguably the most used tool by the orthodontist and their staff?',
                      normalized(question, True))
        answer = next(node for node in question.all()
                      if 'fragment' in node.attrs.get('class', '').split())
        self.assertEqual(normalized(answer), 'IMHO: Computers')

    def test_alex_delivers_the_task_without_a_separate_task_slide(self):
        references = [node.attrs['data-external-replace']
                      for node in parsed(DECK / 'index.html').all('section')
                      if 'data-external-replace' in node.attrs]
        alex = references.index('slides/alex-moullas.html')
        self.assertEqual(references[alex + 1], 'slides/main-message.html')
        self.assertNotIn('slides/lecture-task.html', references)
        document = parsed(DECK / references[alex])
        notes = next(document.all('aside'))
        final = [node for node in notes.all('p')
                 if node.attrs.get('class') == 'pn-say'][-1]
        self.assertIn('Today, I want to show you why these problems persist',
                      normalized(list(final.all('strong'))[-1]))

    def test_timing_and_presenter_notes_follow_the_plan(self):
        references = [node.attrs['data-external-replace']
                      for node in parsed(DECK / 'index.html').all('section')
                      if 'data-external-replace' in node.attrs]
        elapsed = 0
        for index, reference in enumerate(references):
            with self.subTest(reference=reference):
                document = parsed(DECK / reference)
                sections = list(document.all('section'))
                self.assertEqual(len(sections), 1)
                section = sections[0]
                start = 'Pre-start' if index == 0 else f'{elapsed // 60:02d}:{elapsed % 60:02d}'
                self.assertEqual(section.attrs.get('data-start'), start)
                duration = int(section.attrs['data-duration'])
                self.assertGreaterEqual(duration, 0)
                elapsed += duration
                notes = [node for node in document.all('aside')
                         if 'notes' in node.attrs.get('class', '').split()]
                self.assertEqual(len(notes), 1)
                self.assertIn(start, normalized(notes[0]))
                self.assertTrue(list(notes[0].all('p')))
        self.assertEqual(elapsed, 45 * 60)

    def test_opening_and_main_message_preserve_approved_wording(self):
        opening = parsed(DECK / 'slides/sharing-question.html')
        self.assertEqual(normalized(opening, True), "What's wrong with sharing data this way?")
        message = parsed(DECK / 'slides/main-message.html')
        expected = ' '.join(re.findall(
            r'^> (.*)$', (DECK.parent / 'design/B-main-messages.md').read_text(), re.M))
        self.assertEqual(normalized(message, True), expected)

    def test_local_assets_resolve_and_backgrounds_retain_course_opacity(self):
        files = [DECK / 'index.html', *sorted((DECK / 'slides').glob('*.html'))]
        for source in files:
            for node in parsed(source).all():
                for attribute in ('src', 'href', 'data-background-image'):
                    value = node.attrs.get(attribute)
                    if not value:
                        continue
                    parts = urlsplit(value)
                    if parts.scheme or parts.netloc or not parts.path:
                        continue
                    path = unquote(parts.path)
                    if path.startswith('/lectures/'):
                        target = ROOT / path.removeprefix('/lectures/')
                    else:
                        target = DECK / path
                    with self.subTest(source=source.name, attribute=attribute, value=value):
                        self.assertTrue(target.exists(), str(target))
                        if node.tag == 'img':
                            self.assertTrue(node.attrs.get('alt'), source.name)
                if 'data-background-image' in node.attrs:
                    self.assertEqual(node.attrs.get('data-background-opacity'), '0.2')

    def test_shared_closing_is_loaded_without_copying_its_visible_markup(self):
        close = parsed(DECK / 'slides/close.html')
        external = [node.attrs['data-external'] for node in close.all()
                    if 'data-external' in node.attrs]
        self.assertEqual(external, ['../../../open-ortho-org.html#h2, img'])
        self.assertEqual(list(close.all('img')), [])

    def test_paradox_preserves_premises_and_audience_reported_absence(self):
        document = parsed(DECK / 'slides/clinical-informatics-paradox.html')
        visible = normalized(document, True)
        for phrase in ('The Clinical Informatics Paradox',
                       'Computers are among our most-used clinical tools.',
                       'Such training is largely absent from most medical school curricula.',
                       'So where are all the clinical-informatics classes?'):
            self.assertIn(phrase, visible)
        self.assertGreaterEqual(len(list(document.all('li'))), 3)
        notes = normalized(next(document.all('aside')))
        self.assertIn('So surely you must have had dozens of classes on computers '
                      'throughout your education, undergrad, dental school, and now, right?', notes)
        self.assertIn('shaken their heads', notes)
        self.assertIn('zero', notes)
        self.assertIn('residents', notes)

    def test_clinical_work_need_reuses_the_plug_cartoon(self):
        document = parsed(DECK / 'slides/need-work.html')
        images = list(document.all('img'))
        self.assertEqual(len(images), 1)
        self.assertEqual(images[0].attrs['src'],
                         '/lectures/assets/img/NoOrthoCompatibility_Plug.jpg')
        self.assertTrue(images[0].attrs.get('alt'))

    def test_manual_sharing_traces_recipient_work_repetition_and_retained_copy(self):
        document = parsed(DECK / 'slides/manual-sharing.html')
        flow = next(node for node in document.all('ol')
                    if 'm1-sharing-flow' in node.attrs.get('class', '').split())
        steps = list(flow.all('li'))
        self.assertEqual(len(steps), 4)
        self.assertEqual([normalized(next(step.all('h3'))) for step in steps], [
            'Find the images', 'Extract them', 'Find or add the contact',
            'Select the recipient and send',
        ])
        self.assertIn('Photograph the screen', normalized(steps[1]))
        self.assertIn('Search contacts', normalized(steps[2]))
        self.assertIn('Add if missing', normalized(steps[2]))
        self.assertIn('Wrong person?', normalized(steps[3]))
        retained = next(node for node in document.all('div')
                        if 'm1-retained-copy' in node.attrs.get('class', '').split())
        self.assertIn('Copies remain on the personal device', normalized(retained))
        self.assertIn('Privacy and control risk—even after sending.', normalized(retained))
        self.assertNotIn(retained, list(flow.all()))
        repeat = next(node for node in document.all('p')
                      if 'm1-sharing-repeat' in node.attrs.get('class', '').split())
        self.assertIn('More images?', normalized(repeat))
        self.assertIn('Repeat finding, extraction and file selection', normalized(repeat))
        notes = normalized(next(document.all('aside')))
        self.assertIn('adding that contact only if missing', notes)
        self.assertIn('Sending it does not remove that local copy', notes)

    def test_ada_slides_lead_with_the_association_and_preserve_topic_subtitles(self):
        slides = {
            'ada-imaging-exchange': 'Dental imaging exchange is already a stated goal',
            'ada-conformance': 'Conformance—not just a DICOM label',
            'ada-metadata': 'More than pixels: metadata makes images findable',
        }
        delivery = 'Even the ADA is behind this: this is what your colleagues say they want'
        for name, subtitle in slides.items():
            with self.subTest(slide=name):
                document = parsed(DECK / f'slides/{name}.html')
                self.assertEqual(normalized(next(document.all('h2'))),
                                 'American Dental Association')
                self.assertEqual(normalized(next(document.all('h3'))), subtitle)
                self.assertIn(delivery, normalized(next(document.all('aside'))))

    def test_slide_plan_describes_the_implemented_deck(self):
        plan = (DECK.parent / 'design/D-slides.md').read_text()
        self.assertIn('matches the implemented', plan)
        self.assertNotIn('not an implemented deck', plan)
        self.assertNotIn('not yet authored', plan)
        self.assertNotIn('still need authoring', plan)
        self.assertNotIn('these cues are not loaded', plan)
        rows = [[cell.strip() for cell in line.strip('|').split('|')]
                for line in plan.splitlines() if re.match(r'^\| \d+ \|', line)]
        references = [node.attrs['data-external-replace']
                      for node in parsed(DECK / 'index.html').all('section')
                      if 'data-external-replace' in node.attrs]
        self.assertEqual(len(rows), len(references))
        for number, (row, reference) in enumerate(zip(rows, references), 1):
            with self.subTest(slide=number):
                document = parsed(DECK / reference)
                section = next(document.all('section'))
                self.assertEqual(int(row[0]), number)
                self.assertEqual(row[1], section.attrs['data-start'])
                self.assertEqual(row[2], section.attrs['data-role'])
                self.assertIn(f'../revised/{reference}', row[4])
                visible = Document(re.sub(r'<aside\b.*?</aside>', '',
                                         (DECK / reference).read_text(),
                                         flags=re.S).replace('<br>', ' ')).root
                copy = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', row[3])
                copy = re.sub(r'\W', '', unescape(re.sub(r'<[^>]+>', ' ', copy)))
                for node in visible.all():
                    if node.tag in ('h2', 'h3', 'p', 'span', 'li') and not any(
                            child.tag in ('h2', 'h3', 'p', 'span', 'li')
                            for child in node.all()):
                        self.assertIn(re.sub(r'\W', '', normalized(node)), copy)
                for node in document.all():
                    for attribute in ('src', 'data-background-image'):
                        if attribute in node.attrs:
                            self.assertIn(Path(node.attrs[attribute]).name, row[4])
                notes = next(document.all('aside'))
                cues = [node for node in notes.children if hasattr(node, 'tag')
                        and node.tag == 'p'] + list(notes.all('li'))
                for note in cues:
                    cue = normalized(note)
                    plain = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', row[5])
                    plain = normalized(Document(plain.replace('**', '')).root)
                    self.assertIn(cue, plain)

    def test_presenter_scripts_separate_speech_actions_and_reference(self):
        references = [node.attrs['data-external-replace']
                      for node in parsed(DECK / 'index.html').all('section')
                      if 'data-external-replace' in node.attrs]
        action_classes = {'pn-pause', 'pn-point', 'pn-next-fragment', 'pn-next-slide',
                          'pn-remain-silent', 'pn-questions', 'pn-action'}
        for number, reference in enumerate(references, 1):
            with self.subTest(slide=number):
                document = parsed(DECK / reference)
                notes = next(document.all('aside'))
                children = [node for node in notes.children if hasattr(node, 'tag')]
                link = children.pop(0)
                self.assertEqual(link.tag, 'link')
                self.assertEqual(link.attrs.get('rel'), 'stylesheet')
                self.assertEqual(link.attrs.get('href'), '/lectures/assets/css/presenter-notes.css')
                self.assertEqual(children[0].attrs.get('class'), 'pn-meta')
                self.assertNotIn('INTERNAL', normalized(children[0]))
                self.assertNotIn('SAY =', normalized(children[0]))
                self.assertEqual(children[-1].tag, 'details')
                self.assertEqual(children[-1].attrs.get('class'), 'pn-reference')
                self.assertNotIn('open', children[-1].attrs)
                summary = next(children[-1].all('summary'))
                self.assertEqual(normalized(summary), '')
                self.assertEqual(summary.attrs.get('aria-label'), 'Reference')
                self.assertFalse(any('style' in node.attrs for node in notes.all()))
                script = children[1:-1]
                speech = [node for node in script if node.attrs.get('class') == 'pn-say']
                self.assertEqual(bool(speech), number != 1)
                actions = [node for node in script if node.attrs.get('class') in action_classes]
                self.assertTrue(actions)
                for node in script:
                    self.assertEqual(node.tag, 'p')
                    self.assertIn(node.attrs.get('class'), {'pn-say', *action_classes})
                    text = normalized(node)
                    self.assertNotRegex(text, r'^(?:SAY|PAUSE|POINT|NEXT SLIDE|NEXT FRAGMENT|QUESTIONS):')
                    self.assertFalse(text.startswith('['))
                fragment_cues = [node for node in actions
                                 if node.attrs.get('class') == 'pn-next-fragment']
                fragments = [node for node in document.all()
                             if 'fragment' in node.attrs.get('class', '').split()]
                self.assertEqual(len(fragment_cues), len(fragments))
                self.assertEqual(script[-1].attrs.get('class'),
                                 'pn-questions' if number == len(references) else 'pn-next-slide')
                if number not in (1, len(references)):
                    self.assertEqual(script[-1].text(), '')

    def test_oecd_sequence_asks_before_explaining_and_precedes_review(self):
        references = [node.attrs['data-external-replace']
                      for node in parsed(DECK / 'index.html').all('section')
                      if 'data-external-replace' in node.attrs]
        start = references.index('slides/shared-exchange-design.html') + 1
        self.assertEqual(references[start:start + 5], [
            'slides/vendor-lock-in-question.html',
            'slides/why-vendors-restrict-exchange.html',
            'slides/why-vendors-open-exchange.html',
            'slides/making-exchange-work.html', 'slides/review.html',
        ])
        question = parsed(DECK / references[start])
        self.assertEqual(normalized(next(question.all('h2'))),
                         'Why do vendors lock us in—and why would they adopt open standards?')
        fragments = [node for node in question.all()
                     if 'fragment' in node.attrs.get('class', '').split()]
        self.assertEqual(len(fragments), 1)
        self.assertIn('Organisation for Economic Co-operation and Development',
                      normalized(fragments[0]))
        self.assertEqual(next(question.all('section')).attrs['data-duration'], '75')
        self.assertNotIn('slides/oecd-competition.html', references)
        notes = normalized(next(question.all('aside')))
        for cue in ('raise your hand', '60-page paper', 'Do you know what the OECD is?'):
            self.assertIn(cue, notes)
        for reference in references[start:start + 4]:
            document = parsed(DECK / reference)
            visible = Document(re.sub(r'<aside\b.*?</aside>', '',
                                      (DECK / reference).read_text(), flags=re.S)).root
            visible_links = [node.attrs.get('href', '') for node in visible.all('a')]
            self.assertTrue(any('73a083a9-en.pdf#page=' in link for link in visible_links))
            self.assertIn('Body', next(document.all('section')).attrs['data-role'])
        for reference in references[start + 1:start + 4]:
            bullets = next(parsed(DECK / reference).all('ul'))
            self.assertEqual(len(list(bullets.all('li'))), 3)
            for bullet in bullets.all('li'):
                self.assertIn('fragment', bullet.attrs.get('class', '').split())
        introduction = normalized(question, True)
        self.assertIn('Organisation for Economic Co-operation and Development', introduction)
        self.assertIn('60-page', introduction)
        self.assertIn('Not a study of dental vendors', introduction)
        for phrase in ('founded in 1961', 'European governments, the US and Canada',
                       'Marshall Plan', 'Cold War', 'funded by member governments',
                       'competition-policy staff', 'government delegates and invited experts',
                       '9 June', 'no paper-specific funder is disclosed',
                       'European Commission', 'UK competition authority'):
            self.assertIn(phrase, introduction)


if __name__ == '__main__':
    unittest.main()
