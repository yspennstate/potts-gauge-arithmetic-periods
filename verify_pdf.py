from pathlib import Path as P
import os,hashlib,json,statistics,sys,re
import pymupdf as fitz
d=P(__file__).resolve().parent
tex=d/'potts-periods.tex'
pdf=d/'potts-periods.pdf'
doc=fitz.open(pdf)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
source=tex.read_text(encoding="utf-8")
pages=[p.get_text() for p in doc]
text='\n'.join(pages)
counts=[len(t) for t in pages]
labels=re.findall(r'\\label\{([^}]+)\}',source)
references=re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',source)
citations=set(s for group in re.findall(r'\\cite(?:\[[^][]*\])?\{([^}]+)\}',source) for s in group.split(','))
bib=set(re.findall(r'\\bibitem\{([^}]+)\}',source))
checks={}
def need(name,ok):
 checks[name]=bool(ok)
 if not ok: print("FAIL",name)
need('notation appears exactly once in contents',len(re.findall(r'\bNotation\b',pages[0]))==1)
need('one notation heading',len(re.findall(r'\bNotation\b',' '.join(pages[1:])))==1)
need('unique labels',len(labels)==len(set(labels)))
need('all equation and section references',not set(references)-set(labels))
need('references and bibliography agree',citations==bib)
need('all pages have content',min(counts)>180)
need('no unresolved text', '??' not in text and '\ufffd' not in text)
need('no local paths or private identifiers',not re.search(r"(?i)[a-z]:[\\/]|/(?:users|home)/|[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}|github[_]pat[_]|private[\s_-]?(?:key|draft)|\bTODO\b|FIXME",source.replace('https://','').replace('http://','')))
need('no embedded files',doc.embfile_count()==0)
need('all fonts embedded',all(bool(doc.extract_font(f[0])[-1]) for p in doc for f in p.get_fonts()))
need('declarations present',all(x in text for x in ['101041711','4101/25','530550103','BRAG','Convex Nexus','equity','management','OpenAI Codex']))
funding = "\\section*{Funding}\nThe research program of which this paper forms a part was supported by the European Research Council (ERC) under the European Union's Horizon Europe research and innovation program (grant agreement No.~101041711). It was also supported by Convex Nexus Capital, the Israel Science Foundation (grant 4101/25), and Axia through the BRAG Research Partnership. Google Cloud provided computational resources to the research program through its education credits program (credit 530550103).\n\n"
need('funding block equals release source', source.count(funding)==1)
need('no text outside page',all(10<=w[0] and 10<=w[1] and w[2]<pg.rect.width-10 and w[3]<pg.rect.height-10 for pg in doc for w in pg.get_text('words')))
need('no prohibited links',all(not a.get("uri") or a['uri'].startswith('https://') for pg in doc for a in pg.get_links()))
log=d/'potts-periods.log'
if log.exists():
 l=log.read_text(encoding='utf-8',errors='replace')
 flags=[line for line in l.splitlines() if re.search(r'(^! |LaTeX Warning:|Package .+ Warning:|Overfull |Missing character|multiply defined|undefined references)',line)]
 need('clean final LaTeX log',not flags)
 if flags:print(flags[:6])
print(json.dumps(dict(pages=len(doc),page_chars=counts,source_sha256=digest(tex),pdf_sha256=digest(pdf),checks=checks),indent=2))
if not all(checks.values()):sys.exit(1)
