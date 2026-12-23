# td.py ADDR FILE: aligned diff of one variant file
import sys,pickle; sys.path.insert(0,'tools')
from beam import *; from diff import instructions, objdump; import re; from difflib import SequenceMatcher; from pathlib import Path
A=int(sys.argv[1],16); r=compile_texts({'t':open(sys.argv[2]).read()},{'t':P.flags_at(A)})['t']
if isinstance(r,str): print(r[-600:]); sys.exit()
Path('build/try/t.o').write_bytes(r); F_=load_functions()
def key(x):
    x=re.sub(r'(?<=\(r2\)).*','',re.sub(r'^(lwz|lfs|lfd|addi)( \w+,)-?\w+\(r2\)',r'\1\2TOC(r2)',x)); return re.sub(r'(^b\w*[+-]? (?:cr\d,)?)(?:0x)?[0-9a-f]+(?: .*)?$',r'\1',x)
def tx(l): return [re.sub(r'<[.]?(?:fn|stub)_.*?>','',re.sub(r'f{12}(?=[0-9a-f]{4}\b)','',x[1].split('#')[0])).strip() for x in l]
d=objdump(['-dr','build/try/t.o']); ours=tx(instructions(re.search(rf'^[0-9a-f]+ <\.fn_{A:08x}>:\n(.*?)(?:\n\n|\Z)',d,re.S|re.M).group(1)))
th=tx(instructions(objdump(['-D',f'--start-address={A:#x}',f'--stop-address={A+F_[A]:#x}','orig/EBOOT.elf'])))
for op,i1,i2,j1,j2 in SequenceMatcher(None,[key(x) for x in th],[key(x) for x in ours],autojunk=False).get_opcodes():
    for i in range(max(i2-i1,j2-j1)): print(f'  {" " if op=="equal" else "*"} {(th[i1+i] if i1+i<i2 else ""):32}| {ours[j1+i] if j1+i<j2 else ""}')
