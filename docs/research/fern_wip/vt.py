# vt.py [-t SECS] ADDR=FILE...: coordinate descent over field types of the 20-byte V block and the integer members of every struct
import sys,re
from pk8 import desc
from itertools import product
T=30; av=sys.argv[1:]; sys.argv=sys.argv[:1]
if av[0]=='-t': T=float(av[1]); av=av[2:]
for p in av:
    a,f=p.split('=')
    s=re.sub(r'\n// as.*','',open(f).read()); s=re.sub(r'^#include.*\n','',s,flags=re.M)
    o={}
    m=re.search(r'struct V \{[^\n]*?((?:u32|int|void\*) a[^\n]*?\be;)',s)
    if m:
        o['V']=[m[1]]+[' '.join(t) for t in product(['void* a;','u32 a;'],['void* b;','u32 b;','int b;'],['void* c;','u32 c;','int c;'],['u64 d;','s64 d;'],['void* e;','u32 e;','int e;'])]
        s=s[:m.start(1)]+'@{V}'+s[m.end(1):]
    n=0
    def r(q):
        global n
        body=q[0]
        def one(w):
            global n
            n+=1; k='m%d'%n; t=w[1]
            o[k]=[t]+[x for x in (['u32','int','void*'] if t in('u32','int','void*') else ['u64','s64']) if x!=t]; return '@{%s} %s;'%(k,w[2])
        return re.sub(r'(?<=[;{ ])(u32|int|void\*|u64|s64) (\w+);',one,body)
    s=re.sub(r'^struct (?!V )[^\n(]*?\};',r,s,flags=re.M)
    g=lambda c,s=s: re.sub(r'@\{(\w+)\}',lambda m:c[m[1]],s)
    print(a,len(o)); 
    try: desc(a,o,g,T)
    except Exception as e: print(a,'ERR',repr(e))
