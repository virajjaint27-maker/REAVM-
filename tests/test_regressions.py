"""Deterministic regression tests; no network or optional video binaries required."""
import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import compare
import frames
import lint_card
import measure


class Regressions(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.directory = Path(self.tmp.name)

    def image(self, name='input.png', size=(32, 32), colour='gray'):
        path = self.directory / name
        Image.new('RGB', size, colour).save(path)
        return path

    def cli(self, script, *args):
        return subprocess.run([sys.executable, str(ROOT / 'scripts' / script),
                               *map(str, args)], text=True, capture_output=True)

    def lint_text(self, text):
        path = self.directory / 'card.md'
        path.write_text(text)
        return lint_card.lint(path)

    def test_small_images_are_finite(self):
        for size in ((1, 1), (1, 10), (10, 1), (2, 2)):
            with self.subTest(size=size):
                result = measure.measure(self.image(size=size))
                json.dumps(result, allow_nan=False)
                self.assertEqual(result['size'], f'{size[0]}x{size[1]}')
                self.assertAlmostEqual(sum(c['coverage'] for c in result['palette']), 1, places=2)

    def test_tiny_identity_comparison(self):
        for size in ((1, 1), (1, 10), (10, 1)):
            path = self.image(size=size)
            proc = self.cli('compare.py', path, '--source', path, '--json')
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertTrue(all(c['state'] == 'PASS' for c in json.loads(proc.stdout)['checks'].values()))

    def test_measure_partial_failure_is_not_success(self):
        proc = self.cli('measure.py', self.image(), self.directory / 'missing', '--json')
        self.assertNotEqual(proc.returncode, 0)
        self.assertEqual(len(json.loads(proc.stdout)), 1)

    def test_corrupt_inputs_have_no_traceback(self):
        bad = self.directory / 'bad.png'
        bad.write_text('not an image')
        for script, args in [('measure.py', [bad]), ('compare.py', [bad, '--source', self.image()])]:
            proc = self.cli(script, *args)
            self.assertNotEqual(proc.returncode, 0)
            self.assertNotIn('Traceback', proc.stderr)

    def test_exif_orientation(self):
        path = self.directory / 'rotated.jpg'
        exif = Image.Exif()
        exif[274] = 6
        Image.new('RGB', (10, 20)).save(path, exif=exif)
        self.assertEqual(measure.size_and_aspect(path), (20, 10, '2:1'))
        self.assertEqual(measure.load(path).shape[:2], (10, 20))

    def test_transparency_is_composited(self):
        path = self.directory / 'alpha.png'
        Image.new('RGBA', (3, 3), (255, 0, 0, 0)).save(path)
        self.assertEqual(measure.load(path).max(), 0)

    def test_palette_coverage_drift(self):
        a = np.zeros((10, 10, 3))
        a[:1] = 1
        b = 1 - a
        distance, _ = compare.palette_distance(a, b)
        self.assertGreater(distance, 18)
        reverse, _ = compare.palette_distance(b, a)
        self.assertAlmostEqual(distance, reverse)

    def test_aspect_ratio_is_machine_readable_drift(self):
        proc = self.cli('compare.py', self.image('wide.png', (64, 32)),
                        '--source', self.image(), '--json')
        self.assertEqual(proc.returncode, 1)
        self.assertIn('aspect', json.loads(proc.stdout)['drift'])

    def test_grain_is_checked(self):
        rng = np.random.default_rng(9)
        path = self.directory / 'noise.png'
        gray = rng.integers(70, 180, (32, 32), dtype=np.uint8)
        Image.fromarray(np.repeat(gray[..., None], 3, axis=2)).save(path)
        proc = self.cli('compare.py', path, '--source', self.image(), '--json')
        self.assertIn('grain', json.loads(proc.stdout)['drift'])

    def test_examples_pass(self):
        for path in (ROOT / 'examples').glob('*.md'):
            with self.subTest(path=path.name):
                self.assertEqual(lint_card.lint(path)[1], [])

    def test_all_templates_fail(self):
        for path in (ROOT / 'templates').glob('*.md'):
            with self.subTest(path=path.name):
                self.assertTrue(lint_card.lint(path)[1])

    def test_transfer_is_card_not_merge(self):
        text = (ROOT / 'examples/example-look-card.md').read_text().replace('mode: single', 'mode: transfer')
        kind, errors = self.lint_text(text)
        self.assertEqual(kind, 'card')
        self.assertFalse(errors)

    def test_fidelity_malformed_scores(self):
        base = (ROOT / 'examples/example-look-card.md').read_text()
        for value in ('-0.5', '1.5', 'NaN', '1..2', 'oops'):
            with self.subTest(value=value):
                self.assertTrue(self.lint_text(base.replace('overall: 0.78', f'overall: {value}'))[1])

    def test_frontmatter_delimiter_inside_string(self):
        fm, body = lint_card.split_front_matter('---\nreavm: 1\nid: "a---b"\n---\nhello')
        self.assertEqual(fm['id'], '"a---b"')
        self.assertEqual(body[-1], 'hello')

    def test_missing_assets_rejected(self):
        text = (ROOT / 'examples/example-look-card.md').read_text().replace('## ASSETS', '## OBJECTS')
        self.assertTrue(any('assets:' in e for e in self.lint_text(text)[1]))

    def test_guess_invariant_rejected(self):
        text = (ROOT / 'examples/example-look-card.md').read_text().replace('1. **Light', '1. [GUESS] **Light')
        self.assertTrue(any('cannot be an invariant' in e for e in self.lint_text(text)[1]))

    def test_source_filename_not_banned_prose(self):
        text = (ROOT / 'examples/example-look-card.md').read_text().replace('reference frame (public, Pinterest)', 'cinematic.jpg')
        self.assertFalse(self.lint_text(text)[1])

    def test_frames_invalid_arguments(self):
        for args in (['--fps', 'nan'], ['--fps', 'inf'], ['--fps', '0'], ['--limit', '0']):
            proc = self.cli('frames.py', 'missing.mp4', *args)
            self.assertEqual(proc.returncode, 2)
            self.assertNotIn('Traceback', proc.stderr)

    def test_frames_stale_output_cannot_pass(self):
        video = self.directory / 'clip.mp4'
        video.touch()
        out = self.directory / 'out'
        out.mkdir()
        stale = out / 'frame_001.png'
        stale.write_bytes(b'old')
        with patch.object(sys, 'argv', ['frames.py', str(video), '--out', str(out)]), \
                patch.object(frames, 'need', return_value='ffmpeg'), \
                patch.object(frames, 'run'), contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(frames.main(), 1)
        self.assertEqual(stale.read_bytes(), b'old')

    def test_frames_success_replaces_only_managed_files(self):
        video = self.directory / 'clip.mp4'
        video.touch()
        out = self.directory / 'out'
        out.mkdir()
        (out / 'frame_099.png').touch()
        (out / 'notes.txt').write_text('keep')
        def fake_run(cmd):
            Path(cmd[-1].replace('%03d', '001')).write_bytes(b'new')
        with patch.object(sys, 'argv', ['frames.py', str(video), '--out', str(out)]), \
                patch.object(frames, 'need', return_value='ffmpeg'), \
                patch.object(frames, 'run', side_effect=fake_run), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(frames.main(), 0)
        self.assertFalse((out / 'frame_099.png').exists())
        self.assertEqual((out / 'frame_001.png').read_bytes(), b'new')
        self.assertEqual((out / 'notes.txt').read_text(), 'keep')


if __name__ == '__main__':
    unittest.main()
