# apply the real V type to a file: qp1.py ADDR FILE SECS
import re,sys
from pk8 import desc
from itertools import permutations,product
a,f,T=sys.argv[1:4]; sys.argv=sys.argv[:1]
s=re.sub(r'\n// as.*','',open(f).read()); s=re.sub(r'^#include.*\n','',s,flags=re.M)
m=re.search(r'struct V \{[^\n]*?((?:u32|int|void\*) a[^\n]*?\be;)',s); s=s[:m.start(1)]+'@V'+s[m.end(1):]
s=re.sub(r'(void set\(const V\* p\)) ?\{[^}]*\}',r'\1 { @P }',s); s=re.sub(r'(void se2\(const V\* p\)) ?\{[^}]*\}',r'\1 { @Q }',s)
s=re.sub(r'(V& operator=\(const V& \w+\)) ?\{[^}]*\}',r'\1 { @R return *this; }',s).replace('operator=(const V& o)','operator=(const V& o)')
s=s.replace('const s64& mx','@Mx') if 0 else s
W=['{ const V& o = *p; %s }'%' '.join('%s = o.%s;'%(x,x) for x in p) for p in permutations('abcde')]
W+=[' '.join('%s = p->%s;'%(x,x) for x in p) for p in permutations('abcde')]
o=dict(V=['void* a; void* b; void* c; s64 d; void* e;','void* a; void* b; void* c; u64 d; void* e;','void* a; void* b; void* c; s64 d; u32 e;',m[1]],P=W,Q=W,R=[' '.join('%s = o.%s;'%(x,x) for x in p) for p in permutations('abcde')])
def types(x,name):
    global s
    k=s.find('struct %s {'%name)
    if k<0: return
    e=s.index('};',k); body=s[k:e]; n=[0]
    def one(w):
        n[0]+=1; key=name+str(n[0]); t=w[1]; o[key]=[t]+[y for y in (['u32','int'] if t in('u32','int') else ['u64','s64'] if t in ('u64','s64') else ['void*','const void*','u32']) if y!=t]; return '@{%s} %s;'%(key,w[2])
    s=s[:k]+re.sub(r'(?<=[;{ ])(u32|int|void\*|const void\*|u64|s64) ([\w, ]+);',one,body)+s[e:]
for n in ('Op','Fh','At','S','I','Nm','G_','SG','Ob'): types(s,n)
def g(c): return re.sub(r'@\{(\w+)\}|@([VPQR])\b',lambda m:c[m[1] or m[2]],s)
if __name__=='__main__': desc(a,o,g,float(T))
