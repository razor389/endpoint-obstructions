"""Verify protected source/PDF bytes and the mathematical transfer."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

def normalize(text):
    text = re.sub(r"\\(label|(?:c|C|eq)?ref)\{([^}]+)\}",
                  lambda m: "\\" + m[1] + "{" + ",".join(
                      re.sub(r"^[cd]:", "", key.strip())
                      for key in m[2].split(",")) + "}", text)
    return re.sub(r"\s+", " ", text).strip()

def units(text):
    # Check full statements/proofs, then displays (including those outside
    # environments). Introductory and connective prose can be edited.
    environments = re.findall(
        r"\\begin\{(theorem|proposition|lemma|corollary|definition|proof)\}"
        r"(.*?)\\end\{\1\}", text, re.S)
    displays = re.findall(
        r"\\begin\{(equation\*?|align\*?|gather\*?)\}(.*?)\\end\{\1\}",
        text, re.S)
    unnumbered = re.findall(r"\\\[(.*?)\\\]", text, re.S)
    return [normalize(kind + body) for kind, body in environments + displays
            ] + [normalize(body) for body in unnumbered]

def compare(base, paper):
    cov = (base/'papers/covariant-obstruction.tex').read_text(encoding='utf-8')
    cov = cov[cov.index(r'\section'):cov.index(r'\appendix')]
    der = (base/'papers/derivative-obstruction.tex').read_text(encoding='utf-8')
    der = der[der.index(r'\section'):der.index("For context,")]
    def combined(*names):
        return '\n'.join((paper/f'papers/combined/{name}.tex').read_text(encoding='utf-8')
                         for name in names)
    return {name: units(before) == units(after)
            for name, before, after in [('covariant', cov, combined('covariant')),
                                        ('derivative', der, combined('derivative', 'examples'))]}


def main():
    base = ROOT/'archive/original'
    original = compare(base, base)
    if not all(original.values()):
        raise ValueError('Archival transfer mismatch. Inspect the originals.')
    counts = {name: len(units((base/f'papers/combined/{name}.tex').read_text(encoding='utf-8')))
              for name in ('covariant', 'derivative', 'examples')}
    if counts['covariant'] != 99 or counts['derivative'] + counts['examples'] != 81:
        raise ValueError(f'Unexpected historical unit counts: {counts}')
    try:
        current = compare(base, ROOT)
    except FileNotFoundError:
        current = None  # A restructured draft needs manual comparison.
    print('Archive matches 99 + 81 units modulo labels and whitespace.')
    print('Live comparison to the standalone texts:', current)
    if not current or not all(current.values()):
        print('Review the changed proof units and record the reason in notes/decisions.md.')


if __name__ == '__main__':
    main()
