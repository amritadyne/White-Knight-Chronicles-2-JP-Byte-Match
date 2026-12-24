from hc import hc
sp=lambda s:[x.strip()+';' for x in s.split(';') if x.strip()]
hc('00b6bb54','._Z1fP1TP1H','struct N { u32 f0; N* f4; u32 f8, f12, f16, f20, f24, f28; inline void in() { @@ } }; struct H { N* n; }; struct T { int x[4]; char* b; int y[5]; char* c; inline N* al() { if (!c) c = b; char* a = (char*)(((u32)c + 7) & ~7); c = a + 32; return (N*)a; } };\nN* f(T* t, H* h) { N* n = t->al(); n->in(); if (h) { if (h->n) { N* o = h->n; h->n = n; n->f4 = o; } else h->n = n; } return n; }',sp('f24 = 0; f0 = 0; f4 = 0; f12 = 0; f8 = 0; f16 = 0; f20 = 0; f28 = 0'))
