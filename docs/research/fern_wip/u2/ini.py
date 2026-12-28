# ini.py ADDR SRC.cpp ...: the cache's init emitted out of line from a solved source
import sys; D7=sys.argv[1:]; sys.argv=['x','1']
import re,itertools; from fz import *
a=D7[0]; T=bat.target(a); J=[]
B=[('b','int grow, u32'),]
for f in D7[1:]:
    s=open(f).read(); s=s.replace('__attribute__((always_inline)) int init','int init'); m=re.search(r'\n    (?:int|bool) init\((.*?)\) \{',s)
    if not m: print('no init',f); continue
    s=re.sub(r'\nextern "C" (?:int|bool) fn_%s\([^;]*?;'%a,'',s); s=re.sub(r'\n(?:int|bool) fn_%s\([^;]*?;'%a,'',s)
    if 'fn_%s('%a in s: s=s.replace('fn_%s('%a,'fn_ext_(',); s=s.replace('extern "C" {','extern "C" int fn_ext_(...);\nextern "C" {',1)
    vt=[p for p in m[1].split(',') if 'value' in p][0].strip()
    IB=['group = id; none = value; grows = grow;','none = value; group = id; grows = grow;','none = value; grows = grow; group = id;','grows = grow; group = id; none = value;','group = id; grows = grow; none = value;','grows = grow; none = value; group = id;']
    cur=[x for x in IB if x in s]; assert cur,f
    LP=re.search(r'for \(u32 i = 0; i < size; i\+\+\) reset\((base\+\+|&base\[i\])\);',s)
    MN=re.search(r'for \((u32|int) i = 0; [^;]*size - 1; i\+\+\) \{[^}]*\}',s)
    FL=re.search(r'u16 a = index\(first\);\s*u16 z = index\(e\);\s*free\.first = a;\s*free\.count = n;\s*free\.last = z;',s)
    for sg,ib,rt,gt,vp,lp,fl,ln in itertools.product((vt,'const resource_ref& value','resource_ref value'),IB,('int','bool'),('bool','int','u8'),('const resource_ref&','resource_ref'),(None,'base++','&base[i]'),(0,1,2),(0,1)):
        J.append((s,m,sg,cur[0],ib,rt,gt,vp,LP,lp,FL,fl,MN,ln,f))
def g(z,keep=0):
    n,(s,m,sg,c,ib,rt,gt,vp,LP,lp,FL,fl,MN,ln,f)=z
    s=s.replace(m[0],m[0].replace([p for p in m[1].split(',') if 'value' in p][0].strip(),sg),1).replace(c,ib,1)
    if lp and LP: s=s.replace(LP[0],LP[0].replace(LP[1],lp),1)
    if fl and FL: s=s.replace(FL[0],['','free.first = index(first); free.last = index(e); free.count = n;','free.first = index(first); free.count = n; free.last = index(e);'][fl],1)
    if ln and MN: s=s.replace(MN[0],'for (int i = 0; i < size - 1; i++) { cache_entry* p = e++; reset(p); p->next = index(e); }',1)
    s+='\nextern "C" %s fn_%s(cache* s, int id, u32 n, %s value, %s grow) { return s->init(id, n, value, grow); }\n'%(rt,a,vp,gt)
    if keep: return s
    r=compf('fn_'+a,n,s,['-O2'])
    return (9999,0,ERR[-1][-300:]) if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),os.path.basename(f),sg,ib,rt,gt,vp,lp,fl,ln)
import random; random.Random(1).shuffle(J); J=J[:int(os.environ.get('N7','300'))]
with ThreadPoolExecutor(4) as ex: R=sorted(zip(ex.map(g,enumerate(J)),range(len(J))),key=lambda r:r[0][0])
print(a,len(T)); [print(*r[0]) for r in R[:3]]
if R[0][0][0]<9999: open(S+'/ini_%s_%03d.cpp'%(a,R[0][0][0]),'w').write(g((0,J[R[0][1]]),1))
