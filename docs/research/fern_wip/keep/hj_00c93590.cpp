struct Mb { int z[6]; };
struct Cl { const char* nm; const Cl* par; int s; int z[3]; const Mb* m; int n; };
const Mb* f(const Cl* c, int i) { int n = c->n; for (const Cl* p = c->par; p; p = p->par) n += p->n; int k = c->n + (i - n); for (const Cl* q = c; q; ) { if (k >= 0) return &q->m[k]; q = q->par; if (q) k += q->n; } return c->m; }
// as ._Z1fPK2Cli 00c93590
