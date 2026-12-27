import sys; exec(open(__import__('os').environ['S']+'/x119.py').read().split('# 00c93590')[0])
H='struct Mb { int z[6]; };\nstruct Cl { const char* nm; const Cl* par; int s; int z[3]; const Mb* m; int n; };\n'
N=['int n = c->n; for (const Cl* p = c->par; p; p = p->par) n += p->n;','int n = c->n; { const Cl* p = c->par; while (p) { n += p->n; p = p->par; } }','const int dn = c->n; int n = dn; for (const Cl* p = c->par; p; p = p->par) n += p->n;','int n = c->n; if (c->par) { const Cl* p = c->par; do { n += p->n; p = p->par; } while (p); }']
K=['int k = c->n + (i - n);','i -= n; int k = c->n + i;','int k = i - n; k = c->n + k;','int k = dn + (i - n);','int l = i - n; int k = dn + l;','i = i - n; i += c->n; int k = i;','n = i - n; n = c->n + n;']
Q=['for (const Cl* q = c; q; ) { if (k >= 0) return &q->m[k]; q = q->par; if (q) k += q->n; } return c->m;','const Cl* q = c; for (;;) { if (k >= 0) return &q->m[k]; q = q->par; if (!q) return c->m; k += q->n; }','const Cl* q = c; while (k < 0) { q = q->par; if (!q) return c->m; k += q->n; } return &q->m[k];','const Cl* q = c; while (k < 0) { q = q->par; if (q == 0) goto no; k += q->n; } return &q->m[k]; no: return c->m;','const Cl* q = c; goto t; l: k += q->n; t: if (k >= 0) return &q->m[k]; q = q->par; if (q) goto l; return c->m;','const Cl* q = c; for (; k < 0; k += q->n) { q = q->par; if (!q) return c->m; } return &q->m[k];','const Cl* q; for (q = c; k < 0; k += q->n) { if (!(q = q->par)) return c->m; } return q->m + k;']
O=[]
for n,k,q in itertools.product(N,K,Q):
    if 'dn' in k and 'dn' not in n: continue
    if k[0]=='n': q=q.replace('k ','n ').replace('[k]','[n]').replace('+ k','+ n')
    O.append(H+'const Mb* f(const Cl* c, int i) { %s %s %s }\n// as ._Z1fPK2Cli 00c93590\n'%(n,k,q))
r=[]
for i in range(0,len(O),40): x,d=bat.score('00c93590',O[i:i+40]); r+=x
print(r); k=min(range(len(r)),key=lambda i:r[i]); go('00c93590',[O[k]])
