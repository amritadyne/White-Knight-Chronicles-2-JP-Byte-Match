extern "C" int fn_0105af08(void*, int); extern "C" int fn_0105af28(void*);
struct E {  int v; int y; u8 b; }; struct T {  u32 n; s8 y; E* e;  u32 id; int z[2];  int rd; int wr; int lk[4]; };
u32 f(T* t, u32* a, u8* b, u32* i) { fn_0105af08(t->lk, 0); *a = 0; u32 r = 0; u32 j = (1 + t->rd) % t->n; if (j != t->wr) { E* e = &t->e[j]; *i = j; *a = t->id; u32 v = e->v; *b = e->b; s8 q193 = e->b; r = v; q193 = 0; } fn_0105af28(t->lk); return r; }
