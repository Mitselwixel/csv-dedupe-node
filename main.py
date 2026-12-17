"""Write the Node CSV-dedupe program to /output/entry.txt."""

from pathlib import Path

ENTRY = """// CSV dedupe: header once, then first occurrence of each data line.
import {readFileSync, writeFileSync, readdirSync, mkdirSync} from 'node:fs';
import {basename, dirname, join} from 'node:path';
const input = process.argv[2] ||
  join('/input', readdirSync('/input').find(n => n.endsWith('.in')));
const output = process.argv[3] || join('/output', basename(input, '.in') + '.out');
const text = readFileSync(input, 'utf8');
const lines = text ? text.split('\\n') : [];
if (text.endsWith('\\n')) lines.pop(); // final newline
if (lines.length > 1 && lines.at(-1) === '') lines.pop(); // trailing blank
const seen = new Set();
const kept = lines.length ? [lines[0]] : [];
for (let i = 1; i < lines.length; i++) {
  const before = seen.size;
  seen.add(lines[i]);
  if (seen.size > before) kept.push(lines[i]);
}
mkdirSync(dirname(output), {recursive: true});
writeFileSync(output, kept.length ? kept.join('\\n') + '\\n' : '');
"""


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
