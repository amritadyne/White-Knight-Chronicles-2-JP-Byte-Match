import itertools,re,os; S=os.environ['S']; import fl
W='#include "wkc2.h"\n'
V=[]
for t in ('char','u8'):
 for b in ('if (p == 0) return -21; *(By13*)p = *(const By13*)"200912101400"; return 0;','int r = -21; if (p) { *(By13*)p = *(const By13*)"200912101400"; r = 0; } return r;','int r = -21; if (p) { r = 0; *(By13*)p = *(const By13*)"200912101400"; } return r;','int r = -21; if (p != 0) { __builtin_memcpy(p, "200912101400", 13); r = 0; } return r;','if (p == 0) return -21; __builtin_strcpy(p, "200912101400"); return 0;','int r = 0; if (p == 0) r = -21; else __builtin_strcpy(p, "200912101400"); return r;','if (p) { __builtin_strcpy(p, "200912101400"); return 0; } return -21;'):
  V.append(W+'struct By13 { %s c[13]; };\nint f(char* p) { %s }\n// as ._Z1fPc 00a5a8ac\n'%(t,b))
fl.fl('00a5a8ac',V)
V=[]
for T in ('u32','int'):
 for c in ('!p || !p->a || p->b <= 3 || n > 8','p == 0 || p->a == 0 || p->b < 4 || n > 8'):
  for r in ('if (fn_00a40438((u8*)p->a, n) != 0) return -1; if (fn_00a40438((u8*)p->a + 2, 0) != 0) return -1; return 4;','u8* q = (u8*)p->a; if (fn_00a40438(q, n) != 0) return -1; if (fn_00a40438(q + 2, 0) != 0) return -1; return 4;','u8* q = (u8*)p->a; if (fn_00a40438(q, n) == 0 && fn_00a40438(q + 2, 0) == 0) return 4; return -1;','u8* q = (u8*)p->a; if (fn_00a40438(q, n)) return -1; q += 2; if (fn_00a40438(q, 0)) return -1; return 4;','u8* q = (u8*)p->a; if (fn_00a40438(q, n) != 0) return -1; q += 2; return fn_00a40438(q, 0) != 0 ? -1 : 4;'):
   for nt in ('u32','u16'):
    V.append(W+'struct Bu { u8* a; u32 b; };\nextern "C" int fn_00a40438(u8*, u16);\nint f(Bu* p, %s n) { if (%s) return -1; %s }\n// as ._Z1fP2Buj 00a771a0\n'%(nt,c,r))
    V[-1]=V[-1] if nt=='u32' else V[-1].replace('Buj','But')
fl.fl('00a771a0',V)
V=[]
for a in ('int r = fn_00a771a0(b, 8); if (r == -1) return r; Bu q; q.a = A; q.b = 4; r = fn_00a77230(b, r, 9, 24, &q); if (r == -1) return r; r = fn_00a77230(b, r, 2, 28, p->b); return r;','int r = fn_00a771a0(b, 8); if (r == -1) return r; Bu q; q.a = A; q.b = 4; r = fn_00a77230(b, r, 9, 24, &q); if (r == -1) return r; return fn_00a77230(b, r, 2, 28, p->b);','Bu q; int r = fn_00a771a0(b, 8); if (r != -1) { q.a = A; q.b = 4; r = fn_00a77230(b, r, 9, 24, &q); if (r != -1) r = fn_00a77230(b, r, 2, 28, p->b); } return r;'):
  for sg in ('int','u32'):
   V.append(W+'struct Bu { void* a; u32 b; }; struct Pk { u32 a; Bu* b; };\nextern "C" { int fn_00a771a0(Bu*, u32); int fn_00a77230(Bu*, int, %s, %s, Bu*); }\nint f(Bu* b, Pk* p) { %s }\n// as ._Z1fP2BuP2Pk 00a76330\n'%(sg,sg,a.replace('A;','p;')))
fl.fl('00a76330',V)
V=[]
for L in ('for (int i = 0; i < g->n; i++) if (fn_00bc97a0(g->v[i], s) == 0) return i; return -1;','int n = g->n; for (int i = 0; i < n; i++) if (fn_00bc97a0(g->v[i], s) == 0) return i; return -1;','int n = g->n; char** v = g->v; for (int i = 0; i < n; i++) if (fn_00bc97a0(v[i], s) == 0) return i; return -1;','int n = g->n; char** v = g->v; int i; for (i = 0; i < n; i++, v++) if (fn_00bc97a0(*v, s) == 0) return i; return -1;','int n = g->n; char** v = g->v; int i; for (i = 0; i < n; i++) if (!fn_00bc97a0(v[i], s)) goto o; i = -1; o: return i;'):
  for sg in ('const char* s','volatile char* s_c','void* s_c'):
   for gd in ('extern Gt* g_01534ab0_; ','extern Gs g_01534ab0_; '):
    p=('' if '_c' not in sg else 'const char* s = (const char*)s_c; ')+('Gt* g = g_01534ab0_; ' if 'Gt' in gd else 'Gs* g = &g_01534ab0_; ')
    V.append(W+'struct Gt { u32 z[13]; char** v; int n; }; typedef Gt Gs;\nextern "C" int fn_00bc97a0(const char*, const char*);\n'+gd+'\nint f(%s) { %s%s }\n// as ._Z1fPKc 00a7ba50\n'%(sg,p,L))
fl.fl('00a7ba50',V)
