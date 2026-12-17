import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'templates' / 'make_shorts.py'

class ShortSubtitleTest(unittest.TestCase):
    def test_trim_against_rendered_pixels(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            source = root / 'source.mp4'
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i',
                            'color=black:s=180x320:r=4:d=5', '-c:v', 'libx264', str(source)], check=True)
            srt = root / 'source.srt'
            srt.write_text('''1
00:00:00,000 --> 00:00:01,000
OUTSIDE

2
00:00:01,500 --> 00:00:02,500
FIRST

3
00:00:03,000 --> 00:00:04,500
LAST

4
00:00:04,500 --> 00:00:05,000
OUTSIDE
''', encoding='utf-8')
            local = root / 'local.srt'
            local.write_text('''1
00:00:00,000 --> 00:00:00,500
FIRST

2
00:00:01,000 --> 00:00:02,000
LAST
''', encoding='utf-8')

            def render(out, options):
                subprocess.run([sys.executable, str(SCRIPT), '--input', str(source),
                                '--start', '00:00:02', '--duration', '2', '--output', str(out),
                                *options], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                return subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(out),
                    '-vf', 'format=gray', '-f', 'rawvideo', '-'])

            shifted = render(root / 'shifted.mp4', ['--srt', str(srt)])
            expected = render(root / 'local.mp4', ['--srt', str(local), '--srt-timing', 'clip'])
            plain = render(root / 'plain.mp4', [])
            self.assertEqual(shifted, expected)
            size = 1080 * 1920
            self.assertEqual(len(shifted), 8 * size)
            self.assertNotEqual(shifted[:size], plain[:size])
            self.assertEqual(shifted[2*size:3*size], plain[2*size:3*size])
            self.assertNotEqual(shifted[7*size:], plain[7*size:])

if __name__ == '__main__':
    unittest.main()
