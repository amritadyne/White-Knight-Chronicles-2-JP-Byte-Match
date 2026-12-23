# t.py FILE [-d] [-n]: functions v<k>_<addr8> (C linkage) scored against addr; -d diff of the best per address
import sys,re,struct; sys.path.insert(0,'tools')
import beam as B
from beam import *
from diff import instructions, objdump
f=Path(sys.argv[1]); src=f.read_text()
fl=[x for x in sys.argv[2:] if x.startswith('-') and x not in('-d','-a')]
o=Original();F_=load_functions()
r=compile_texts({'t':src},{'t':fl or B.P.flags_at(0x20000)})['t']
if isinstance(r,str): print(r[-1500:]); sys.exit()
Path('build/try/t.o').write_bytes(r); ob=Object(r); best={}
for n,sec,st,sz in ob.functions():
    m=re.fullmatch(r'\.(\w*?)_?([0-9a-f]{8})(?:C1E\w+)?',n)
    if not m or int(m.group(2),16) not in F_: continue
    a=int(m.group(2),16); s=R.score(ob.section_bytes(sec)[st:st+sz],o.read(a,F_[a]),reloc_masks(ob,sec,st,sz))
    print(n[1:],'MATCH' if s[2] else s[0]); best.setdefault(a,[]).append((s[0],n))
def key(x):
    x=re.sub(r'(?<=\(r2\)).*','',re.sub(r'^(lwz|lfs|lfd|addi)( \w+,)-?\w+\(r2\)',r'\1\2TOC(r2)',x)); return re.sub(r'(^b\w*[+-]? (?:cr\d,)?)(?:0x)?[0-9a-f]+(?: .*)?$',r'\1',x)
def tx(l): return [re.sub(r'<[.]?(?:fn|stub)_.*?>','',re.sub(r'f{12}(?=[0-9a-f]{4}\b)','',x[1].split('#')[0])).strip() for x in l]
if '-d' in sys.argv:
    d=objdump(['-dr','build/try/t.o'])
    for a,l in best.items():
        l=sorted(l)
        if l[0][0]==0: continue
        if 'stub_' in l[0][1]: continue
        for _,n in (l if '-a' in sys.argv else l[:1]):
            ours=tx(instructions(re.search(rf'^[0-9a-f]+ <{re.escape(n)}>:\n(.*?)(?:\n\n|\Z)',d,re.S|re.M).group(1)))
            th=tx(instructions(objdump(['-D',f'--start-address={a:#x}',f'--stop-address={a+F_[a]:#x}','orig/EBOOT.elf'])))
            print('==',n)
            for op,i1,i2,j1,j2 in SequenceMatcher(None,[key(x) for x in th],[key(x) for x in ours],autojunk=False).get_opcodes():
                for i in range(max(i2-i1,j2-j1)):
                    print(f'  {" " if op=="equal" else "*"} {(th[i1+i] if i1+i<i2 else ""):32}| {ours[j1+i] if j1+i<j2 else ""}')
