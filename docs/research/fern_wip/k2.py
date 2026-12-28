from k1 import *
print('-----')
def put(a,c,fl='sg'):
    s=open(S+'/h_%s.cpp'%a).read(); open(S+'/q3/%s_%s.cpp'%(fl,a),'w').write('// '+c+'\n'+s)
put('00c1b99c','Deleting destructor of a two-level class; small-block heap.'); put('00c1d694','Sets flag bits through the virtual getter and setter.'); put('00c1d71c','Clears flag bits through the virtual getter and setter.'); put('00bd4064','Looks a block up and hands it on with its payload.')
H='extern "C" { void* fn_00bc3440(u32 n, u32 al); void fn_00bc2ee0(void* d, const void* s, u32 n); void fn_00bc3490(void* p, u32 n); }\nstruct E { u32 w[59]; };\nstruct A { u32 cap, n; E* p; };\n'
fs=[]
for c,o,sz in itertools.product(('if (a->cap > c) return; %s','if (c >= a->cap) { %s }','if (a->cap <= c) { %s }'),('a->cap = c; a->p = q;','a->p = q; a->cap = c;'),('c * sizeof(E)',)):
    fs.append(H+'extern "C" void @(A* a, u32 c)\n{\n    '+c%('E* q = (E*)fn_00bc3440(c * sizeof(E), 16); fn_00bc2ee0(q, a->p, a->n * sizeof(E)); if (a->p) fn_00bc3490(a->p, a->cap * sizeof(E)); '+o)+'\n}\n')
if G('00bdf938',fs,D=14)[0]==0: put('00bdf938','Grows an array of 236-byte records.')
# vector records
V='typedef __vector float vf;\nstruct R { u32 k, z1, z2, z3; vf v; vf w; };\nstruct L { u32 z0, n, cap, zc, z10, z14, z18; char* p; };\n'
fs=[]
for b in ('R* r = (R*)(a->p + a->n * 48); r->v = e->v; *(vf*)r = *(vf*)e; r->k2 = e->k2; ++a->n;',):
  pass
R2='struct V3 { __vector float v; V3& operator=(const V3& o) { v = o.v; return *this; } };\n'
for rs,body in itertools.product(('struct R { V3 a, b; u32 k; };\n','struct R { __vector float a, b; u32 k; };\n'),('L_ = *e;','R* r = L_; r->a = e->a; r->b = e->b; r->k = e->k;','a->p[a->n] = *e;','R& r = a->p[a->n]; r = *e;','R* r = &a->p[a->n]; r->k = e->k; r->a = e->a; r->b = e->b;')):
    b=body.replace('L_ =','a->p[a->n] =').replace('= L_','= a->p + a->n')
    if ';' in b:
      for f in ('if (a->cap > a->n) { %s ++a->n; }','if (a->n < a->cap) { %s a->n++; }','if (a->n >= a->cap) return; %s ++a->n;'):
        fs.append(R2+rs+'struct L { u32 z0, n, cap, z[4]; R* p; };\nextern "C" void @(L* a, const R* e) { '+f%b+' }\n')
if G('00bddcd4',fs,D=40)[0]==0: put('00bddcd4','Appends a record of two vectors and a word.')
