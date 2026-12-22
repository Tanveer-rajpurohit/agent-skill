"""Run: python -m unittest test_slop_scan   (from this folder)"""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import slop_scan


def ids(source: str, name: str = "page.tsx") -> set[str]:
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / name
        path.write_text(source, encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            slop_scan.scan(path)
    prefix = f"{path}:"
    return {line[len(prefix):].split(":")[1].split(" ")[0] for line in out.getvalue().splitlines()}


class Spacing(unittest.TestCase):
    def test_on_scale_values_pass(self):
        for value in ("p-[12px]", "mt-[32px]", "gap-[48px]", "py-[128px]", "gap-x-[16px]",
                      "p-[1.5rem]", "-mt-[1px]", "w-[347px]", "top-[calc(100%-13px)]"):
            self.assertNotIn("19", ids(f'<div className="{value}" />'), value)

    def test_off_scale_values_are_flagged(self):
        for value in ("p-[26px]", "mt-[7px]", "-ml-[13px]", "space-y-[22px]", "gap-x-[18px]",
                      "inset-x-[15px]", "md:pt-[30px]", "p-[1.1rem]", "p-[12.5px]"):
            self.assertIn("19", ids(f'<div className="{value}" />'), value)

    def test_css_declarations(self):
        self.assertIn("19", ids(".a { padding: 12px 26px; }", "a.css"))
        self.assertIn("19", ids("<div style={{ marginTop: '7px' }} />"))
        self.assertNotIn("19", ids(".a { padding: 12px 32px; margin: 0 auto; }", "a.css"))
        self.assertNotIn("19", ids(".a { font-size: 13px; letter-spacing: 1px; }", "a.css"))


class Fonts(unittest.TestCase):
    def test_default_fonts_are_flagged_however_they_load(self):
        for source, name in (
            ("const inter = Inter({ subsets: ['latin'] })", "layout.tsx"),
            ("import { Inter } from 'next/font/google'", "layout.tsx"),
            ("import { Space_Grotesk } from 'next/font/google'", "layout.tsx"),
            ("const s = Instrument_Serif({ weight: '400' })", "fonts.ts"),
            ("body { font-family: Inter, sans-serif; }", "a.css"),
            ("body { font-family: 'Space Grotesk'; }", "a.css"),
            ("sans: ['Inter', 'sans-serif']", "tailwind.config.ts"),
            ('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400" />', "index.html"),
            ("@import '@fontsource-variable/inter';", "a.css"),
        ):
            self.assertIn("10", ids(source, name), source)

    def test_words_that_only_contain_inter_pass(self):
        for source in ("const x = setInterval(tick, 10)", "new IntersectionObserver(cb)",
                       "<p>International, Interactive</p>", "useInter(value)"):
            self.assertNotIn("10", ids(source), source)


class Defaults(unittest.TestCase):
    def test_cream_with_terracotta(self):
        self.assertIn("D1", ids(":root { --bg: #FAF9F5; --accent: #cc785c; }", "a.css"))
        self.assertNotIn("D1", ids(":root { --bg: #F1F2F6; }", "a.css"))

    def test_plain_ts_only_gets_font_and_spacing_checks(self):
        self.assertEqual(set(), ids("const particles = 'welcome back' // a -- b", "a.ts"))


if __name__ == "__main__":
    unittest.main()
