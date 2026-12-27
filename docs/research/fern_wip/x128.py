import sys; exec(open(__import__('os').environ['S']+'/x119.py').read().split('# 00c93590')[0])
import random; random.seed(3)
# 00c93590: getMember via getNumDeclared... : while loop over class
H='struct Mb { int z[6]; };\nstruct Cl { const char* nm; const Cl* par; int s; int z[3]; const Mb* m; int n; int ni() const { int r = n; const Cl* p = par; while (p) { r += p->n; p = p->par; } return r; } int nj() const { int r = n; for (const Cl* p = par; p; p = p->par) r += p->n; return r; } int nk() const { int r = 0; const Cl* p = this; while (p) { r += p->n; p = p->par; } return r; } };\n'
O=[]
for n in ['c->ni()','c->nj()','c->nk()']:
  for k in ['int k = i - %s; k += c->n;','int k = c->n + (i - %s);','int k = i - %s + c->n;','int k = c->n + i - %s;','const int t = %s; int k = c->n + (i - t);','int k = c->n; k += i - %s;','int k = c->n; k -= %s - i;']:
    for q in ['const Cl* q = c; while (k < 0) { q = q->par; if (!q) return &c->m[0]; k += q->n; } return &q->m[k];','for (const Cl* q = c; ; k += q->n) { if (k >= 0) return &q->m[k]; q = q->par; if (!q) return &c->m[0]; }','const Cl* q = c; do { if (k >= 0) return &q->m[k]; q = q->par; if (q) k += q->n; } while (q); return &c->m[0];','const Cl* q = c; if (k < 0) { do { q = q->par; if (!q) return &c->m[0]; k += q->n; } while (k < 0); } return &q->m[k];']:
      O.append(H+'const Mb* f(const Cl* c, int i) { %s %s }\n// as ._Z1fPK2Cli 00c93590\n'%(k%n,q))
      O.append(H.replace(' };\n',' const Mb* f(int i) const; };\n').replace('const Cl* f','')+('const Mb* Cl::f(int i) const { %s %s }\n// as ._ZNK2Cl1fEi 00c93590\n'%(k%n,q)).replace('c->','this->').replace('= c;','= this;'))
O=[o.replace('struct Mb { int z[6]; const Mb* f(int i) const; };','struct Mb { int z[6]; };') for o in O]
r=[];D=[]
for i in range(0,len(O),40): x,d=bat.score('00c93590',O[i:i+40]); r+=x
print(sorted(set(r))); k=min(range(len(r)),key=lambda i:r[i]); go('00c93590',[O[k]])
