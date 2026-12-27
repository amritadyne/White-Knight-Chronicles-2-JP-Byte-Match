# zf.py OUT FILE...: a zero register of its own that only feeds `stw` holds 0.0f: those members are floats
import sys,re,os,subprocess; sys.path.insert(0,'tools/research/menu'); import vary
from concurrent.futures import ThreadPoolExecutor
def groups(a):
    r=subprocess.run(['bash','build/menu/LL.sh',a],capture_output=True,text=True).stdout; G=[]; cur={}
    for l in re.split(r'[\n;]',r):
        m=re.search(r'\bli (r\d+),0$',l.strip())
        if m: cur[m[1]]=[]; G.append((m[1],cur[m[1]])); continue
        m=re.search(r'\b(st[bhwd])u? (r\d+),(-?\d+)\((r\d+)\)',l)
        if m and m[2] in cur: cur[m[2]].append((m[1],int(m[3]))); continue
        m=re.search(r'\b(?!st|cmp|b)\w+\.? (r\d+)[,\s]',l)
        if m and m[1] in cur: del cur[m[1]]
    return [g for _,g in G if g and all(k=='stw' for k,_ in g)]
def forms(s,a):
    G=groups(a); R=[]; done=[]
    for n,g in enumerate(G[:6]):
        O={o&0xffff for _,o in g}
        t=re.sub(r'\bs->a(\d+) = (?:\(u32\)\(0\)|0);',lambda m:'*(float*)&s->a%s = 0.0f;'%m[1] if int(m[1])&0xffff in O else m[0],s)
        t=re.sub(r'\bFIELD\((?:u32|int), ([^;]{1,60}?), (-?\d+)\) = (?:\(u32\)\(0\)|0);',lambda m:'FIELD(float, %s, %s) = 0.0f;'%(m[1],m[2]) if int(m[2])&0xffff in O else m[0],t)
        if t!=s: R.append(('zf%d'%n,t))
    return R
def run(f):
    s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; F=forms(s,a)
    if not F: return None
    z0=z=vary.score(s)[0]; b=s; k=[]
    for _ in range(3):
        r=min(((vary.score(t)[0],n,t) for n,t in forms(b,a)),key=lambda q:q[0],default=None)
        if not r or r[0]>=z: break
        z,b=r[0],r[2]; k.append(r[1])
    if z<z0:
        o='build/try/ti/done/' if z==0 else sys.argv[1]+'/'; os.makedirs(o,exist_ok=True); open(o+a+'.cpp','w').write(b)
    return a,z0,z,'+'.join(k)
def g(f):
    try: r=run(f)
    except Exception as e: r=(f,repr(e)[:80])
    if r: print(*r,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
