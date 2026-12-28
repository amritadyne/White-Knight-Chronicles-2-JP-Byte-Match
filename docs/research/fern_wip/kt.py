import sys,os,re,glob,itertools
from tr import *
S=os.environ['S']; J=[]
AL=['void* a; u32 b, c;','u32 a, b, c;','void* a; int b, c;','void* a; u32 b; int c;','void* a; int b; u32 c;','int a, b, c;','char* a; u32 b, c;','void* a; void* b; u32 c;','void* a, *b, *c;']
for f in sorted([S+'/'+x for x in sys.argv[1:]]):
    m=re.findall(r'(?<![0-9a-f])(00[0-9a-f]{6})',os.path.basename(f))
    if not m: continue
    s=open(f).read()
    if 'u32 a, b, c; mem_pool(int id)' not in s and 'fn_0002b' not in s: continue
    a=m[-1]
    if '@' in s: s=s.replace('@','fn_'+a)
    sy=re.findall(r'\b(fn_00[0-9a-f]{6})\([^;{]*\)\s*\{',s); sym=sy[-1] if sy else 'fn_'+a
    mm=re.search(r'\{ (u32 a, b, c;) ',s)
    if not mm: print('?',os.path.basename(f)); continue
    fl=['-O2']
    r=go(a,[s.replace(mm[1],x,1) for x in AL],fl=fl,sym=sym)
