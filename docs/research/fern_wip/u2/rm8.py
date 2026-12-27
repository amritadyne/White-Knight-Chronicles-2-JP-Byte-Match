import itertools,re,os; S=os.environ['S']; import fl
W='#include "wkc2.h"\n'
V=[]
D='static const char v_[] = "200912101400";\n'
for src in ('*(const By13*)"200912101400"','*(const By13*)v_','*v2_'):
 for b in ('int r = -21; if (p) { r = 0; X } return r;','int r = -21; if (p) { X r = 0; } return r;','if (!p) return -21; X return 0;'):
  for ini in ('struct By13 { char c[13]; }; ','struct By13 { char c[13]; By13& operator=(const By13& o) { __builtin_memcpy(c, o.c, 13); return *this; } }; ','struct By13 { char c[13]; By13& operator=(const By13& o) { for (int i = 0; i < 13; i++) c[i] = o.c[i]; return *this; } }; '):
   for pt in ('By13* p','char* p'):
    X=('*p = %s;' if 'By' in pt else '*(By13*)p = %s;')%src
    V.append(W+ini+'\n'+(D if 'v_)' in src+')' or 'v_' in src else '')+('static const By13* const v2_ = (const By13*)"200912101400";\n' if 'v2_' in src else '')+'int f(%s) { %s }\n// as ._Z1fP%s 00a5a8ac\n'%(pt,b.replace('X',X),'4By13' if 'By' in pt else 'c'))
fl.fl('00a5a8ac',V)
V=[]
for c in ('!p || !p->a || p->b <= 3 || n > 8',):
  for b in ('int r; if (C) goto e; if (A != 0) goto e; if (B != 0) goto e; return 4; e: return -1;','if (C) { e: return -1; } if (A != 0) goto e; if (B != 0) goto e; return 4;','if (C) { e: return -1; } if (A != 0) goto e; int r = 4; if (B != 0) goto e; return r;','if (C || A != 0 || B != 0) return -1; return 4;','if (!(C) && A == 0 && B == 0) return 4; return -1;','return (C || A || B) ? -1 : 4;','if (!p) return -1; if (!p->a) return -1; if (p->b <= 3 || n > 8) return -1; if (A) return -1; if (B) return -1; return 4;'):
   for a2 in ('p->a','q'):
    for nt in ('u32','int'):
     b2=b.replace('C',c).replace('A','fn_00a40438(%s, n)'%a2).replace('B','fn_00a40438(%s + 2, 0)'%a2)
     if a2=='q': b2=b2.replace('!p->a','!(q = p->a)'); b2='u8* q; '+b2
     V.append(W+'struct Bu { u8* a; u32 b; };\nextern "C" int fn_00a40438(u8*, u16);\nint f(Bu* p, %s n) { %s }\n// as ._Z1fP2Buj 00a771a0\n'%(nt,b2))
fl.fl('00a771a0',V)
V=[]
for L in ('int n = g->n; if (n > 0) { char** v = g->v; int i = 0; do { if (fn_00bc97a0(*v, s) == 0) return i; v++; } while (++i != n); } return -1;','int n = g->n; if (n > 0) { char** v = g->v; for (int i = 0; i < n; i++) if (fn_00bc97a0(v[i], s) == 0) return i; } return -1;','int n = g->n; if (n <= 0) return -1; char** v = g->v; for (int i = 0; i < n; i++) if (fn_00bc97a0(v[i], s) == 0) return i; return -1;','int n = g->n; for (int i = 0; i < n; i++) if (fn_00bc97a0(((char* const*)g->v)[i], s) == 0) return i; return -1;','int n = g->n; int i; for (i = 0; i < n; i++) if (fn_00bc97a0(g->v[i], s) == 0) return i; return -1;'):
  for sg in ('const char* s','volatile char* s_c'):
   for gd in ('extern Gt* g_01534ab0_; ','extern Gs g_01534ab0_; ','Gs g_01534ab0_;\n'):
    for cd in ('const char*','const char* const&',):
     for vt in ('char** v','char* const* v','char* v0; int x[0]; char** v'):
      p=('' if '_c' not in sg else 'const char* s = (const char*)s_c; ')+('Gt* g = g_01534ab0_; ' if 'Gt' in gd else 'Gs* g = &g_01534ab0_; ')
      V.append(W+'struct Gt { u32 z[13]; %s; int n; }; typedef Gt Gs;\nextern "C" int fn_00bc97a0(const char*, const char*) %s;\n'%('char* const* v' if 'const* v' in vt else 'char** v','throw()' if '&' in cd else '')+gd+'\nint f(%s) { %s%s }\n// as ._Z1fPKc 00a7ba50\n'%(sg,p,L.replace('char** v =','char* const* v =')))
fl.fl('00a7ba50',V)
