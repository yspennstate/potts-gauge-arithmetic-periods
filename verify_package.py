from pathlib import Path
from hashlib import sha256
import re
import subprocess
import sys
import json

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def main():
    d=Path(__file__).resolve().parent
    for line in (d/'SHA256SUMS').read_text(encoding='utf8').splitlines():
        ref,name=line.split('  ',1)
        if not re.fullmatch(r'[A-Za-z0-9._-]+',name) or digest(d/name)!=ref:
            raise ValueError('hash mismatch '+name)
    from witness import small_example,boundary
    src=(d/'potts-periods.tex').read_text(encoding='utf8')
    section=src.split(r'\label{ar:example}',1)[1].split(r'\section{',1)[0]
    rows = re.findall(r'^([1-4]{2})&[ ]*([^\n]+)',section,re.M)
    printed = [(tuple(map(int,p)),tuple(int(i)-1 for i in a))
               for a,bits in rows for p in re.findall('[0-2]{4}',bits)]
    if printed!=small_example():
        raise ValueError('printed table differs')
    line=next(row for row in section.splitlines() if row.strip().startswith('3,'))
    path=list(map(int,re.findall(r'\d+',line)))
    mat=boundary(printed)
    signs=[]
    for i,j in zip(path,path[1:]):
        (r,)=[-row[i-1]*row[j-1] for row in mat if row[i-1]*row[j-1]]
        signs.append(r)
    if path[0]!=path[-1] or signs!=[1,-1,1,-1,-1,1]:
        raise ValueError('wrong signed path')
    for program in ('witness','binary'):
        res=subprocess.check_output([sys.executable,'-B',str(d/(program+'.py'))],cwd=d)
        if res.replace(b'\r\n',b'\n')!=(d/(program+'-output.txt')).read_bytes():
            raise ValueError(program+' output changed')
    receipt=json.loads((d/'pdf-check.json').read_bytes())
    for key,name in [('source_sha256','potts-periods.tex'),('pdf_sha256','potts-periods.pdf')]:
        if receipt[key]!=digest(d/name):
            raise ValueError(name+' receipt')
    if not all(receipt['checks'].values()):
        raise ValueError('recorded document check failed')
    print('All recorded hashes, table entries, signs and integer outputs match.')

if __name__=='__main__':
    main()
