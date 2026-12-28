# fixnop.py FILES: callees the original calls without a nop become static noinline stubs, stubs get C linkage (rewrites in place)
import re,sys,struct
from common import *
o=Original(); F=load_functions()
size={}
for f in (F if not isinstance(F,dict) else F.items()):
    try: a,s=f[0],f[1]
    except Exception: a,s=f.address,f.size
    size[a]=s if isinstance(s,int) else getattr(s,'size',s)
def calls(a):
    w=struct.unpack('>%dI'%(size[a]//4),o.read(a,size[a])); r={}
    for i,x in enumerate(w):
        if x>>26==18 and x&3==1:
            d=x&0x3fffffc; d-=0x4000000 if d&0x2000000 else 0
            r['%08x'%(a+4*i+d)]=i+1<len(w) and w[i+1] in (0x60000000,0xe8410028)
        if x>>26==18 and x&3==0:
            d=x&0x3fffffc; d-=0x4000000 if d&0x2000000 else 0
            t=a+4*i+d
            if not a<=t<a+size[a]: r['%08x'%t]=False
    return r
def body(t,n,args):
    t=t.strip()
    if t=='void': return '{ __asm__ volatile ("" : : : "memory"); }'
    if t in('float','double'): return '{ %s r; __asm__ volatile ("" : "=f"(r) : : "memory"); return r; }'%t
    return '{ %s r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }'%t
for p in sys.argv[1:]:
    s=s0=open(p).read(); C={}
    for a in re.findall(r'^// as \S+ (\w{8})',s,re.M): C.update(calls(int(a,16)))
    for x in sorted(set(re.findall(r'\bfn_([0-9a-f]{8})\b',s))):
        if x not in C or C[x]: continue
        rx=re.compile(r'(extern "C" )?((?:const |unsigned |long |struct )*\w+(?:\s*[*&]+)?)\s*\bfn_'+x+r'\(([^()]*(?:\([^()]*\)[^()]*)*)\)\s*(?:__asm__\("[^"]*"\))?\s*(?:throw\(\)\s*)?;')
        m=rx.search(s)
        if not m: print('no decl',p[-12:],x); continue
        d='static %s __attribute__((noinline)) stub_%s(%s) %s'%(m[2].strip(),x,m[3],body(m[2],x,m[3]))
        if re.search(r'__attribute__\(\(noinline\)\)[^(;{]*\bstub_'+x+r'\(',s): d=''
        if m[1] and d: d='extern "C" { '+d+' }'
        s=s[:m.start()]+d+s[m.end():]; s=re.sub(r'\bfn_'+x+r'\b','stub_'+x,s)
    for x in sorted(set(re.findall(r'\bstub_([0-9a-f]{8})\b',s))):
        if C.get(x):
            s=re.sub(r'(?m)^static ([^\n]*?)__attribute__\(\(noinline\)\)([^\n(]*)\bstub_'+x+r'(\([^{]*\)) \{[^\n]*\}$',lambda m:'extern "C" '+m[1]+m[2]+'fn_'+x+m[3]+';',s); s=re.sub(r'\bstub_'+x+r'\b','fn_'+x,s)
    # C linkage for stubs that are not inside an extern "C" block already
    out=[];dep=False
    for l in s.split('\n'):
        if re.match(r'static .*__attribute__\(\(noinline\)\) .*\bstub_\w+\(.*\}\s*$',l) and not dep: l='extern "C" { '+l+' }'
        if re.match(r'extern "C" \{\s*$',l): dep=True
        if re.match(r'\}\s*$',l): dep=False
        out.append(l)
    s='\n'.join(out)
    if s!=s0: open(p,'w').write(s)
