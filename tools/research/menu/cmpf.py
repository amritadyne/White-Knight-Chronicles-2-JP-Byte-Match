# cmpf.py OUTDIR FILE...: comparison operands (swapped, copied to an int/u32 temporary) and pointer parameters tested through a const copy
import sys,re,os; sys.path.insert(0,'build/heron'); import vary
from concurrent.futures import ThreadPoolExecutor
SW={'==':'==','!=':'!=','<':'>','>':'<','<=':'>=','>=':'<='}
def ops(s):
    k=s.index('fn_@A('); a=s.index('{',k)
    for m in re.finditer(r' (==|!=|<=|>=|<|>) ',s[a:]):
        i=a+m.start(); e=a+m.end(); d=0; l=i
        while l>a:
            c=s[l-1]
            if c in ')]': d+=1
            elif c in '([':
                if d==0: break
                d-=1
            elif d==0 and (c in ';{}?,:=' or s[l-2:l] in('&&','||') or s[l-7:l]=='return '): break
            l-=1
        d=0; r=e
        while r<len(s):
            c=s[r]
            if c in '([': d+=1
            elif c in ')]':
                if d==0: break
                d-=1
            elif d==0 and (c in ';{}?,:' or s[r:r+2] in('&&','||')): break
            r+=1
        yield l,r,s[l:i].strip(),m[1],s[e:r].strip()
def forms(s):
    R=[]
    for n,(l,r,x,o,y) in enumerate(ops(s)):
        if not x or not y or len(x)>120 or len(y)>120: continue
        t=lambda q,ty:'({ %s y_ = %s; y_; })'%(ty,q)
        V=[(y,SW[o],x)]
        for ty in ('int','u32'):
            for p,q in ((x,y),(y,x)):
                oo=o if p==x else SW[o]
                if not re.fullmatch(r'-?\w+',p) or not p.lstrip('-')[0].isdigit(): V.append((t(p,ty),oo,q))
                if not re.fullmatch(r'-?\d\w*',q): V.append((p,oo,t(q,ty)))
        for j,(p,oo,q) in enumerate(V):
            lead=' ' if s[l]==' ' else ''; tail=' ' if s[r-1]==' ' else ''
            R.append(('c%d.%d'%(n,j),s[:l]+lead+p+' '+oo+' '+q+tail+s[r:]))
    k=s.index('fn_@A('); a=s.index('{',k); e=s.index(')',k)
    for m in re.finditer(r'([\w ]+)\* ?(\w+)(?=[,)])',s[k+6:e+1]):
        ty,p=m[1].strip(),m[2]
        if 'const' in ty: continue
        h=s[:k+6+m.start()]+m[0].replace(m[1],' const '+ty if m[1][0]==' ' else 'const '+ty).replace(p,p+'_')+s[k+6+m.end():a+1]
        b=s[a+1:]; dec=' %s* %s = (%s*)%s_;'%(ty,p,ty,p)
        R.append(('k'+p,h+dec+b))
        b1=re.sub(r'(!|\(|&& |\|\| )%s(?= ?(\)|&&|\|\||==|!=))'%p,lambda q:q[1]+p+'_',b,count=1)
        if b1!=b: R.append(('K'+p,h+dec+b1))
        b2=re.sub(r'\b%s\b'%p,p+'_',b,count=1)
        R.append(('L'+p,h+dec+b2)); b3=re.sub(r'\b%s\b'%p,p+'_',b,count=2); R.append(('M'+p,h+dec+b3))
    return [(n,t) for n,t in R if t!=s]
def run(f):
    s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; z0=z=vary.score(s)[0]; k=[]
    if z>=9 or z==0: return a,z0,z,''
    for _ in range(3):
        P=[]
        for n,t in forms(s):
            P.append((vary.score(t)[0],n,t))
            if P[-1][0]<=z*.5: break
        P.sort(key=lambda q:q[0])
        if not P or P[0][0]>=z: break
        z,n,s=P[0]; k.append(n)
        if z==0: break
    if z<z0:
        o='build/try/ti/done/' if z==0 else sys.argv[1]+'/'
        os.makedirs(o,exist_ok=True); open(o+a+'.cpp','w').write(s)
    return a,z0,z,'+'.join(k)
def g(f):
    try: r=run(f)
    except Exception as e: r=(f,repr(e)[:80])
    print(*r,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
