# pad.py OUT FILE...: tries other types for the unknown bytes of structs (char aliases everything), bool members, return type, d before v
import sys,re,os; sys.path.insert(0,'tools/research/menu'); import vary
from concurrent.futures import ThreadPoolExecutor
P=r'\bchar (z\w*\[)'
def forms(s):
    a=re.search(r'// for: (\w+)',s)[1]; R=[]
    for ty in ('bool','u8','signed char'): R.append((ty,re.sub(P,ty+r' \1',s)))
    # only one struct at a time
    for m in list(re.finditer(r'struct (\w+) \{[^{}]*?\bchar z\w*\[.*?\n?\};',s,re.S))[:4]:
        R.append(('b_'+m[1],s[:m.start()]+re.sub(P,r'bool \1',m[0])+s[m.end():]))
    t=re.sub(r'\bu8 (a\d+;)',r'bool \1',s); R.append(('bm',t)); R.append(('bm+b',re.sub(P,r'bool \1',t)))
    for x in ('fn_@A(','fn_%s('%a):
        for y in ('int','void','bool','u64'):
            k='\n%s %s'%(y,x); q=[('\nextern "C" %s %s'%(y,x)),k]
            for z in q:
                if z in s:
                    for n in ('int','bool','u64','s64'):
                        if n!=y and not(y=='void' and n!='u64'): R.append(('r_'+n,s.replace(z,z.replace(y+' '+x,n+' '+x)))); R.append(('r_%s+b'%n,re.sub(P,r'bool \1',s.replace(z,z.replace(y+' '+x,n+' '+x)))))
    D='void* v = w->v; WW* d = (WW*)w;'
    if D in s: t=s.replace(D,'WW* d = (WW*)w; void* v = w->v;'); R.append(('dv',t)); R.append(('dv+b',re.sub(P,r'bool \1',t)))
    return [(n,t) for n,t in R if t!=s]
def run(f):
    s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; z0=z=vary.score(s)[0]; b=s; k=[]
    if z<9:
        for _ in range(3):
            r=min(((vary.score(t)[0],n,t) for n,t in forms(b)),key=lambda q:q[0],default=None)
            if not r or r[0]>=z: break
            z,b=r[0],r[2]; k.append(r[1])
            if z==0: break
    if z<z0:
        o='build/try/ti/done/' if z==0 else sys.argv[1]+'/'; os.makedirs(o,exist_ok=True); open(o+a+'.cpp','w').write(b)
    return a,z0,z,'+'.join(k)
def g(f):
    try: r=run(f)
    except Exception as e: r=(f,repr(e)[:80])
    print(*r,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
