# retry.py ADDR...: apply known idiom rewrites to the best source in keep/ and rescore; zeros go to hkok after try.py says 100 %
import sys,os,re,subprocess; S=os.environ['S']; os.environ.setdefault('FL','-O3 -fno-strict-aliasing -fno-exceptions')
import bat
OLD='FL* q = &f[k]; void* p = q->get(); if (p) return p; return fn_00c8e418(this, k, s);'
AL=['FL* q = &f[k]; void* p = q->h; if (p) { q->n--; q->h = ((ND*)p)->nx; } else p = fn_00c8e418(this, k, s); return p;',
    'FL* q = &f[k]; void* p = q->get(); if (!p) p = fn_00c8e418(this, k, s); return p;',
    'FL* q = &f[k]; ND* p = q->h; if (p) { q->n--; q->h = p->nx; } else p = (ND*)fn_00c8e418(this, k, s); return p;',
    'FL* q = &f[k]; void* r = q->h; if (!r) r = fn_00c8e418(this, k, s); else { q->n--; q->h = ((ND*)r)->nx; } return r;']
def vs(s): return [s.replace(OLD,a) for a in AL] if OLD in s else []
for a in sys.argv[1:]:
    p=S+'/keep/hj_%s.cpp'%a; s=open(p).read(); V=[s]+vs(s); r,D=bat.score(a,V)
    k=min(range(len(V)),key=lambda i:r[i]); print(a,r,flush=True)
    if r[k]<r[0]: open(p,'w').write(V[k])
