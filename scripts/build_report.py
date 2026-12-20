#!/usr/bin/env python3
"""Build report.html from REPORT.md — tiny deterministic md->html (headings,
paragraphs, lists, tables, inline code/bold/italic/links). Site-styling parity:
same header/nav/footer and classes as the idea pages."""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def inline(s):
    s = esc(s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', s)
    return s

def convert(md: str) -> str:
    out, buf = [], []
    def flush():
        if buf:
            out.append('<p>' + ' '.join(buf) + '</p>'); buf.clear()
    lines = md.split('\n'); i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s\-:|]+\|$', lines[i+1].strip()):
            flush()
            hdr = [c.strip() for c in ln.strip().strip('|').split('|')]
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith('|'):
                rows.append([c.strip() for c in lines[j].strip().strip('|').split('|')]); j += 1
            t = ['<div class="table-scroll"><table class="spec">',
                 '<thead><tr>' + ''.join(f'<th scope="col">{inline(c)}</th>' for c in hdr) + '</tr></thead>',
                 '<tbody>']
            for r in rows:
                t.append('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>')
            t.append('</tbody></table></div>')
            out.append('\n'.join(t)); i = j; continue
        if not ln.strip():
            flush(); i += 1; continue
        m = re.match(r'^(#{1,4})\s+(.*)$', ln)
        if m:
            flush(); lvl = len(m.group(1))
            out.append(f'<h{lvl}>' + inline(m.group(2)) + f'</h{lvl}>'); i += 1; continue
        if ln.strip() == '---':
            flush(); out.append('<hr>'); i += 1; continue
        m = re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)$', ln)
        if m:
            flush()
            ordered = m.group(2)[0].isdigit()
            tag = 'ol' if ordered else 'ul'
            items = []
            while i < len(lines):
                mm = re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)$', lines[i])
                if not mm or (mm.group(2)[0].isdigit() != ordered): break
                items.append('<li>' + inline(mm.group(3)) + '</li>'); i += 1
            out.append(f'<{tag}>' + ''.join(items) + f'</{tag}>')
            continue
        if ln.startswith('> '):
            flush(); out.append('<blockquote>' + inline(ln[2:]) + '</blockquote>'); i += 1; continue
        buf.append(inline(ln)); i += 1
    flush()
    return '\n'.join(out)

NAV = '''<header class="site-head">
  <div class="wrap">
    <a class="brand" href="index.html">Program Agents, With Memory<small>Idea briefs · research project · Dec 2026</small></a>
    <nav aria-label="Site"><ul>
      <li><a href="index.html">Start</a></li>
      <li><a href="idea-program-memory.html">Backmatter</a></li>
      <li><a href="idea-incident-memory.html">Round Two</a></li>
      <li><a href="idea-delivery-history.html">Baserate</a></li><li><a href="idea-dependency-broker.html">Dependency Broker</a></li>
      <li><a href="compare.html">Compare</a></li>
      <li><a aria-current="page" href="report.html">Full report</a></li>
    </ul></nav>
  </div>
</header>'''

def main():
    md = (ROOT / 'REPORT.md').read_text()
    body = convert(md)
    html = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta name="description" content="Research report: where AI agents with persistent memory could fit '
            'in technical program management, PMO work, and engineering teams. Landscape, pain evidence, scored idea '
            'long list, deep dives, sources.">\n<title>Full report — Program agents with memory (research project)</title>\n'
            '<link rel="stylesheet" href="assets/style.css">\n</head>\n<body>\n'
            '<a class="skip-link" href="#main">Skip to content</a>\n' + NAV +
            '\n<main id="main">\n<nav class="pagebar" aria-label="Page"><div class="wrap"><a href="index.html">Start</a><a href="compare.html">Compare</a><a href="report.html">Full report</a><a href="#main">Jump to top</a></div></nav>\n<div class="wrap prose">\n' + body +
            '\n</div>\n</main>\n<footer class="site-foot"><div class="wrap"><p>Research compiled Dec 20, 2026 · static site, '
            'no tracking, no cookies, system fonts only. · <a href="index.html">All ideas</a> · '
            '<a href="https://github.com/mattmaximum/pm-agents-research">GitHub</a></p></div></footer>\n</body>\n</html>\n')
    (ROOT / 'report.html').write_text(html)
    print('wrote report.html', len(html), 'chars')

if __name__ == '__main__':
    main()
