"""asm.py's listing with the handle idioms of include/wkc2_ref.h folded.
  python3 tools/research/fold.py ADDR... [-p]
`~Res 88(r3)`, `~Ref<2> 0(r28)`, `Ref.inc ...` stand for the inlined release or
addref (`+` lines: instructions scheduled into it); `ext rA,rB` is the 32-bit
extension, `L` a callee in the same file, `T` one behind another TOC. Landing
pads are left out without -p: they follow from the objects."""
import sys,re,subprocess
def fold(lines,pads=False):
    L=[l.strip() for l in lines]; pos={}
    items=[]
    for l in L:
        m=re.match(r'([!>]?)\s*(\d+) (.*)',l)
        if m: items.append((int(m[2]),m[1],m[3]))
    idx={n:i for i,(n,_,_) in enumerate(items)}
    out=[];i=0;tg=set()
    while i<len(items):
        n,mk,t=items[i]
        if mk=='!' and not pads: out.append('... pads'); break
        m=re.match(r'lwzu? (r\d+),(-?\d+)\((r\d+)\)$',t); j=i+1
        if m:
            # find compare+branch within 4
            for k in range(i+1,min(i+6,len(items)-1)):
                if re.match(r'cmpwi (cr\d,)?%s,0$'%m[1],items[k][2]):
                    b=None
                    for q in range(k+1,min(k+7,len(items))):
                        b=re.match(r'beq[-+]? -> (\d+)$',items[q][2])
                        if b: break
                    if b and int(b[1]) in idx and idx[int(b[1])]>q:
                        e=idx[int(b[1])]; body=[x[2] for x in items[q+1:e]]
                        calls=[re.search(r'fn_(\w+)',x)[1] for x in body if x.startswith('bl ')]
                        extra=[items[z][2] for z in range(i+1,q) if z!=k]
                        kind=None
                        if calls==['00bc3740']: kind='~Res'
                        elif calls and set(calls)<={'00bc3750','000f3500'} and calls[-1]=='000f3500':
                            r5=[x for x in body if re.match(r'li r5,',x)]; kind='~Ref<%d>'%((int(r5[-1].split(',')[1])-4)//8)
                        elif calls==['00bc3750']: kind='~RefArr'
                        elif calls==['00bc37a0']: kind='Res.inc'
                        elif not calls and len(body)<=6 and any(x.startswith('addi') and x.endswith(',1') for x in body): kind='Ref.inc'
                        if kind:
                            out.append('%s%d %s %s(%s)%s'%(mk,n,kind,m[2],m[3],' u' if 'lwzu' in t else ''))
                            out+= ['   + '+x for x in extra]; i=e; j=None
                    break
        if j is None: continue
        out.append('%s%d %s'%(mk,n,t)); i+=1
    return out
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x!='-p']
    r=subprocess.run([sys.executable,'tools/research/asm.py']+a,capture_output=True,text=True).stdout
    for x,y in ((r'clrldi (r\d+,r\d+),32',r'ext \1'),(r'cr7,',''),(r'\(other toc\)','T'),(r'\(same file\)','L'),(r' \[.*\]',''),(r'(?m)^ *','')): r=re.sub(x,y,r)
    for f in re.split(r'(?m)^(?=== )',r)[1:]:
        h,*b=f.split('\n'); print(h); print('\n'.join(fold(b,'-p' in sys.argv)))
