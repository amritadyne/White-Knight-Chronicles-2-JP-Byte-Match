"""ptrf.py OUTDIR FILE...: retype members tested against zero as pointers.

GCC 4.1 predicts `p != 0` as likely when p has a pointer type, and that decides
the block layout and the branch hints. A cast is folded away, so the member has
to be read through a pointer-typed lvalue: *(void**)&(member). Drops
__builtin_expect as well. One change at a time, keeps what lowers the score.
"""
import sys,os,re,multiprocessing as mp
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),'tools','tools/research','tools/research/menu']
import vary
LV=r'(?:[A-Za-z_]\w*(?:\[[\w ]+\])?(?:(?:->|\.)\w+(?:\[[\w ]+\])?)+)'
def balanced(s,i):
    d=0
    for k in range(i,len(s)):
        d+=(s[k]=='(')-(s[k]==')')
        if d==0: return k+1
    return -1
def expects(s):
    r=[]; i=0
    while True:
        i=s.find('__builtin_expect(',i)
        if i<0: return r
        k=balanced(s,i+16); e=s[i+17:k-1].rsplit(',',1)[0]
        r.append((i,k,'(%s)'%re.sub(r'\)\s*!= 0\s*$',')',e))); i+=17
def atoms(s):
    b=s.rfind('extern "C" {'); r=[]
    f=re.search(r'fn_(?:@A|[0-9a-f]{8})\([^;{]*\)\s*\{',s[b:] if b>=0 else s)
    st=0
    for m in re.finditer(r'fn_(?:@A|[0-9a-f]{8})\([^;{]*\)\s*\{',s): st=m.end()
    for m in re.finditer(LV,s[st:]):
        a,z=st+m.start(),st+m.end(); after=s[z:z+30]; before=s[max(0,a-24):a]
        t=re.match(r'\)*\s*(==|!=)\s*(?:\((?:int|u32|void\*)\))?\(?0\b',after)
        if t or re.search(r'(?:!|if \(|while \(|&& |\|\| )(?:\((?:int|u32)\)\(?)?$',before) and re.match(r'\)*\s*(\)|&&|\|\||\?)',after): r.append((a,z))
    for m in re.finditer(r'(FIELD|FLD)\((u32|int),',s[st:]):
        a=st+m.start(); z=balanced(s,a+len(m.group(1)))
        if re.match(r'\)*\s*(==|!=)\s*(?:\((?:int|u32|void\*)\))?\(?0\b',s[z:z+30]): r.append((a,z))
    return sorted(set(r))
def one(a):
    out,f=a
    try:
        s=vary.resolve(open(f).read()); z0=z=vary.score(s)[0]
        for rnd in range(6):
            c=[]
            for i,k,e in expects(s): c.append(s[:i]+e+s[k:])
            for i,k in atoms(s):
                if s[i:k].startswith(('FIELD','FLD')): t=s[:i]+re.sub(r'\((u32|int),','(void*,',s[i:k],1)+s[k:]
                else: t=s[:i]+'(*(void**)&%s)'%s[i:k]+s[k:]
                c.append(t)
                for x in [t]:
                    for i2,k2,e in expects(x): c.append(x[:i2]+e+x[k2:])
            b=(z,None)
            for t in c[:80]:
                v=vary.score(t)[0]
                if v<b[0]-1e-9: b=(v,t)
                if v==0: break
            if not b[1]: break
            z,s=b
            if z==0: break
        ad=os.path.basename(f)[:8]
        if z<z0: open('build/try/ti/done/%s.cpp'%ad if z==0 else '%s/%s.cpp'%(out,ad),'w').write(s)
        return ad,z0,z
    except Exception as e: return f,repr(e)[:90]
if __name__=='__main__':
    with mp.Pool(int(os.environ.get('J','4'))) as p:
        for r in p.imap_unordered(one,[(sys.argv[1],f) for f in sys.argv[2:]]):
            print(*r,'EXACT' if r[-1]==0 else ('*' if len(r)==3 and r[2]<r[1] else ''),flush=True)
