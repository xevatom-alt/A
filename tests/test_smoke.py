import pathlib
import unittest

class SmokeTest(unittest.TestCase):
    def test_readme(self):
        self.assertTrue(pathlib.Path('README.md').read_text().startswith('# A'))

if __name__ == '__main__':
    unittest.main()
