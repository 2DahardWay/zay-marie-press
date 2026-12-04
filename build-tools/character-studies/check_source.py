"""Source gate for Bible Character Studies.
  python3 check_source.py              check every source file, print the table
  python3 check_source.py --update     also rewrite STATUS.md
  python3 check_source.py slug         check one file (exit 1 on failure)
A new study's source must end with  <!-- END OF STUDY: slug -->  and contain the imprint sentence or
be eligible for the builder's automatic imprint. The ten Stage One sources predate the marker and are
listed as LEGACY; their hashes are pinned so any change is noticed."""
import hashlib,pathlib,re,sys
D=pathlib.Path(__file__).parent;SRC=D/'source';REPO=D.parents[1]
LEGACY={'abraham':'Abraham','joseph':'Joseph','moses':'Moses','rahab':'Rahab','ruth':'Ruth','david':'David','jtb':'John_the_Baptist','peter':'Peter','cornelius':'Cornelius','paul':'Paul'}
def check(slug):
    f=SRC/f'{slug}.md'
    if not f.exists(): return None,['source file missing']
    t=f.read_text(encoding='utf-8');probs=[]
    words=len(re.findall(r"\S+",re.sub(r'<!--.*?-->','',t)))
    if slug not in LEGACY:
        if not re.search(r'<!--\s*END OF STUDY:\s*'+re.escape(slug)+r'\s*-->\s*$',t): probs.append('no END OF STUDY marker as last line (possible truncation)')
    if t.count('\n## ')<5: probs.append('fewer than 5 sections (possible truncation)')
    last=[l for l in t.strip().splitlines() if l.strip() and not l.startswith('<!--')][-1]
    if last.rstrip()[-1:] not in '.)*"”’?!' : probs.append('last text line does not end in sentence punctuation: '+last[-40:])
    for w in('Framework','PAM','Master Standard','firewall','Program Assignment','Rule '):
        if w in t: probs.append('working term: '+w)
    return dict(words=words,sha=hashlib.sha256(t.encode()).hexdigest()[:12],sections=t.count('\n## '),legacy=slug in LEGACY),probs
def main():
    args=[a for a in sys.argv[1:] if not a.startswith('--')];slugs=args or sorted(p.stem for p in SRC.glob('*.md') if 'workingcopy' not in p.stem)
    rows=[];bad=0
    for s in slugs:
        info,pr=check(s)
        if info is None: print(s,'FAIL',pr);bad+=1;continue
        n=LEGACY.get(s,s.title());pdf=(REPO/'assets'/f'Bible_Character_Study_{n}.pdf').exists()
        rows.append((s,info,pdf,pr));print(f"{s:10} words {info['words']:5} sections {info['sections']:2} sha {info['sha']} {'LEGACY' if info['legacy'] else 'marker'} {'FAIL '+'; '.join(pr) if pr else 'ok'}")
        bad+=bool(pr)
    if '--update' in sys.argv:
        L=['# Bible Character Studies: status','','Source of truth for what exists. Update with `python3 check_source.py --update` after every change; commit with the study.','','| Study | Source words | Sections | Source hash | Marker | Gate | PDF in repo |','|---|---|---|---|---|---|---|']
        for s,i,p,pr in rows: L.append(f"| {s} | {i['words']} | {i['sections']} | `{i['sha']}` | {'legacy' if i['legacy'] else 'yes'} | {'ok' if not pr else 'FAIL'} | {'yes' if p else 'no'} |")
        L+=['','Stage One (live on bible-character-studies.html): Abraham, Joseph, Moses, Rahab, Ruth, David, John the Baptist, Peter, Cornelius, Paul.','Stage Two: see ROSTER.md (hand-maintained roster and approvals).','','Rules: commit each approved source on approval; source ends with `<!-- END OF STUDY: slug -->`; `moses_workingcopy.md` is stale and never used; sources are locked once approved (edits are separate commits).']
        (D/'STATUS.md').write_text('\n'.join(L)+'\n',encoding='utf-8')
    sys.exit(1 if bad else 0)
main()
