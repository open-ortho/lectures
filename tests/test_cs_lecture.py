"""Reusable CS lecture framing and learning resources; not publication approval.

Run from the repository root: python3 -m unittest discover -s tests -v
Ordinary asset URLs resolve against the deck URL; nested external includes use
the importing slide's source directory, as in the repository's Reveal loader.
"""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DECK = ROOT / 'slides/2026-12-biomedical-informatics-for-computer-scientists'
TITLE = 'Biomedical Informatics for Computer Scientists'
DESCRIPTION = (
    'A one-hour introduction to biomedical informatics for computer science students. '
    'The lecture connects familiar computing problems to clinical workflows and '
    'introduces the standards, software, shared infrastructure, and communities '
    'already available in healthcare. The goal is to help future developers '
    'recognize when they can build on existing work—and know where to look—rather '
    'than reinventing data models, interfaces, or isolated proprietary solutions. '
    'Students will leave with starting points for further learning, projects, and '
    'research. No medical background is required.'
)
ORIGINAL_SLIDES = [
    'title', 'names-are-messy', 'fast-heuristics', 'problems', 'wasted-resources',
    'common-infrastructure', 'prototype-tools', 'resources', 'dicom', 'dicom-iods-mwl',
    'dicom-browsers', 'weasis-horos', 'dicom-machine-readable', 'hl7v2', 'hl7v3',
    'fhir', 'fhir-ig', 'snomed', 'dcmtk', 'dcm4che', 'openehr',
]


class Node:
    def __init__(self, tag='', attrs=()):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []

    def all(self, tag=None):
        for child in self.children:
            if isinstance(child, Node):
                if tag is None or child.tag == tag:
                    yield child
                yield from child.all(tag)

    def text(self, exclude_notes=False):
        if exclude_notes and 'notes' in self.attrs.get('class', '').split():
            return ''
        return ''.join(child.text(exclude_notes) if isinstance(child, Node) else child
                       for child in self.children)


class Document(HTMLParser):
    VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
            'meta', 'param', 'source', 'track', 'wbr'}

    def __init__(self, text):
        super().__init__()
        self.root = Node()
        self.stack = [self.root]
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in self.VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.VOID:
            self.stack.pop()

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                self.stack = self.stack[:index]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def parsed(path):
    return Document(path.read_text()).root


def normalized(node, exclude_notes=False):
    return ' '.join(node.text(exclude_notes).split())


def manifest():
    return [node.attrs['data-external-replace']
            for node in parsed(DECK / 'index.html').all('section')
            if 'data-external-replace' in node.attrs]


class CSLecture(unittest.TestCase):
    def setUp(self):
        self.assertTrue((DECK / 'index.html').is_file(), 'Missing reusable CS lecture deck')

    def test_approved_title_aligns_browser_opening_and_catalog(self):
        self.assertEqual(normalized(next(parsed(DECK / 'index.html').all('title'))), TITLE)
        references = manifest()
        self.assertTrue(references)
        self.assertEqual(normalized(next(parsed(DECK / references[0]).all('h2'))), TITLE)
        links = [node for node in parsed(ROOT / 'index.html').all('a')
                 if node.attrs.get('href') ==
                 'slides/2026-12-biomedical-informatics-for-computer-scientists/index.html']
        self.assertEqual([normalized(node) for node in links], [TITLE])

    def test_opening_keeps_qr_and_presenter_identity_without_fixing_pixel_geometry(self):
        opening = parsed(DECK / manifest()[0])
        tables = list(opening.all('table'))
        self.assertEqual(len(tables), 1)
        cells = list(tables[0].all('td'))
        self.assertEqual(len(cells), 2)
        images = list(cells[0].all('img'))
        self.assertEqual(len(images), 1)
        qr = images[0]
        parts = urlsplit(qr.attrs['src'])
        self.assertFalse(parts.scheme or parts.netloc)
        path = unquote(parts.path)
        target = (ROOT / path.removeprefix('/lectures/')
                  if path.startswith('/lectures/') else DECK / path)
        self.assertEqual(target.resolve(), (DECK / 'url_qrcode.svg').resolve())
        self.assertTrue(qr.attrs.get('alt', '').strip())
        self.assertTrue(target.is_file())
        identity = normalized(cells[1])
        for phrase in (TITLE, 'Data, Systems, Standards, and Infrastructure in Healthcare',
                       'For Computer Science Students', 'toni magni, BME - afm@case.edu'):
            self.assertIn(phrase, identity)

    def test_reusable_abstract_matches_metadata_and_lecture_overview(self):
        descriptions = [node.attrs.get('content')
                        for node in parsed(DECK / 'index.html').all('meta')
                        if node.attrs.get('name') == 'description']
        self.assertEqual(descriptions, [DESCRIPTION])
        readme = DECK / 'README.md'
        self.assertTrue(readme.is_file(), 'Missing reusable lecture guide')
        text = readme.read_text()
        self.assertTrue(text.startswith(f'# {TITLE}\n'))
        self.assertIn('## Abstract', text)
        self.assertIn(DESCRIPTION, ' '.join(text.split()))
        self.assertNotIn('Booking copy', text)
        self.assertNotIn(f'```text\n{TITLE}\n```', text)
        self.assertNotIn(f'```text\n{DESCRIPTION}\n```', text)
        for phrase in ('computer science students', 'orientation', '60-minute',
                       'python3 -m unittest discover -s tests -v', 'make serve',
                       'http://127.0.0.1:54385/lectures/slides/'
                       '2026-12-biomedical-informatics-for-computer-scientists/'):
            self.assertIn(phrase, text)
        self.assertRegex(' '.join(text.split()), r'(?i)(?:not.{0,35}rehears|unrehearsed)')

    def test_catalog_description_names_audience_without_booking_length(self):
        rows = [row for row in parsed(ROOT / 'index.html').all('tr')
                if any(a.attrs.get('href') ==
                       'slides/2026-12-biomedical-informatics-for-computer-scientists/index.html'
                       for a in row.all('a'))]
        self.assertEqual(len(rows), 1)
        description = normalized(list(rows[0].all('td'))[1])
        self.assertIn('computer science students', description)
        self.assertLess(len(description), len(DESCRIPTION))

    def test_optional_course_keeps_official_links_and_prerequisite_context_in_guide(self):
        text = ' '.join((DECK / 'README.md').read_text().split())
        for url in (
                'https://omscs.gatech.edu/cs-6440-intro-health-informatics',
                'https://omscs.gatech.edu/cs-6440-intro-health-informatics-course-videos'):
            self.assertIn(f']({url})', text)
        for phrase in ('Georgia Tech', 'CS 6440', 'Jon Duke', 'Elizabeth Shivers',
                       'basic CS', 'programming', 'No health-informatics background',
                       'full course', 'orientation', 'optional', 'not prerequisites'):
            self.assertIn(phrase.casefold(), text.casefold())

    def test_optional_books_keep_bibliographic_facts_scope_and_exact_links_in_guide(self):
        text = ' '.join((DECK / 'README.md').read_text().split())
        for url in (
                'https://books.google.com/books/about/Hacking_Healthcare.html?id=8ZBxeohRSXoC',
                'https://link.springer.com/book/10.1007/978-3-030-91563-6'):
            self.assertIn(f']({url})', text)
        for phrase in ('Hacking Healthcare', 'Fred Trotter', 'David Uhlman',
                       'O’Reilly', '2011', 'US-focused', 'dated', 'not current policy',
                       'Health Informatics on FHIR', 'Mark L. Braunstein',
                       '2022', 'Springer', 'interoperable apps', 'API ecosystem',
                       'CS/IT', 'not the whole field', 'optional', 'not prerequisites'):
            self.assertIn(phrase.casefold(), text.casefold())
        self.assertRegex(text, r'2nd (?:ed\.|edition)')

    def test_starting_points_offers_course_and_book_routes_without_a_second_catalogue(self):
        references = manifest()
        reference = 'slides/starting-points.html'
        self.assertIn(reference, references)
        source = DECK / reference
        self.assertTrue(source.is_file(), 'Missing combined further-learning slide')
        document = parsed(source)
        visible = normalized(document, True).casefold()
        for phrase in ('starting point', 'cs 6440', 'hacking healthcare',
                       'health informatics on fhir'):
            self.assertIn(phrase, visible)
        self.assertIn('optional', visible)
        note_links = {id(link) for note in document.all('aside')
                      if 'notes' in note.attrs.get('class', '').split()
                      for link in note.all('a')}
        links = [node.attrs['href'] for node in document.all('a') if id(node) not in note_links]
        guide_links = [url for url in links if not urlsplit(url).scheme
                       and not urlsplit(url).netloc
                       and (DECK / unquote(urlsplit(url).path)).resolve() ==
                       (DECK / 'README.md').resolve()]
        direct_resources = {
            'https://omscs.gatech.edu/cs-6440-intro-health-informatics',
            'https://books.google.com/books/about/Hacking_Healthcare.html?id=8ZBxeohRSXoC',
            'https://link.springer.com/book/10.1007/978-3-030-91563-6',
        }
        self.assertTrue(guide_links or direct_resources.issubset(links),
                        'Expose the course/books or their reusable guide on the starting-points slide')

    def test_further_learning_guide_distinguishes_evidence_from_full_resource_review(self):
        text = ' '.join((DECK / 'README.md').read_text().split())
        for phrase in ('## Further learning', 'not watched', 'not read'):
            self.assertIn(phrase, text)
        for url in re.findall(r'\]\(([^)]+)\)', text):
            if not urlsplit(url).scheme and not urlsplit(url).netloc:
                path = unquote(urlsplit(url).path)
                self.assertTrue((DECK / path).exists(), url)

    def test_manifest_and_slide_assets_resolve_against_the_deck_url(self):
        references = manifest()
        for source in [DECK / 'index.html', *(DECK / ref for ref in references)]:
            with self.subTest(source=source.name):
                self.assertTrue(source.is_file(), str(source))
                for node in parsed(source).all():
                    for attribute in ('src', 'href', 'data-external-replace',
                                      'data-external', 'data-background-image'):
                        url = node.attrs.get(attribute, '')
                        parts = urlsplit(url)
                        if not url or parts.scheme or parts.netloc or not parts.path:
                            continue
                        path = unquote(parts.path)
                        if path.startswith('/lectures/'):
                            target = ROOT / path.removeprefix('/lectures/')
                        else:
                            base = source.parent if attribute == 'data-external' else DECK
                            target = base / path
                        self.assertTrue(target.exists(), (source.name, url))
                    if node.tag == 'img':
                        self.assertTrue(node.attrs.get('alt', '').strip(), source.name)


if __name__ == '__main__':
    unittest.main()
