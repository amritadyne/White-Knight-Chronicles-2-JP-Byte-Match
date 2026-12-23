# err2.py LOG PATTERN [N]: source lines with that error
import sys,re; sys.path.insert(0,'tools')
from beam import *
fs=re.findall(r'warning: (src/\S+): compile failed',open(sys.argv[1]).read())
T={i:Path(f).read_text() for i,f in enumerate(fs)}
r=compile_texts(T,{i:P.flags_at(0x20000) for i in T}); n=0; seen=set()
for i,x in r.items():
    if not isinstance(x,str): continue
    L=T[i].split('\n')
    for m in re.finditer(r':(\d+): (?:error|internal compiler error): (.*)',x):
        if not re.search(sys.argv[2],m.group(2)): continue
        j=k=min(int(m.group(1)),len(L))-1
        while j>0 and not re.match(r'\S.*\)\s*(?:const )?\{',L[j]): j-=1
        if L[j] in seen: continue
        seen.add(L[j]); n+=1
        if n<=int(sys.argv[3]): print(L[j][:110],'\n     ',L[k].strip()[:260])
print(n)
