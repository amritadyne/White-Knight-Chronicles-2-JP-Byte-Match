from rr3 import *
from wrapg import forms
B=[(' if (C) { r_ = 5; break; }')]
H='''#include "wkc2.h"
struct C16 { u32 m_0, m_4, m_8, m_12; }; struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; C16* m_12; u32* m_16; u32 m_20, m_24; u32* m_28; }; extern Bk g_015346b8_;
'''
V=[]
L='__builtin_expect(!o, 0)'
for x in ('g_015346b8_.m_8 != 1 || !g_015346b8_.m_12 || !g_015346b8_.m_16','g_015346b8_.m_8 != 1 || __builtin_expect(!g_015346b8_.m_12, 0) || __builtin_expect(!g_015346b8_.m_16, 0)'):
 for t in ('if (c->m_0 || c->m_8) return 0; return 2;','if (!c->m_0 && !c->m_8) return 2; return 0;','if (!c->m_0) { if (!c->m_8) return 2; } return 0;','if (c->m_0) return 0; if (c->m_8 != 0) return 0; return 2;','return c->m_0 || c->m_8 ? 0 : 2;'):
  for nl in (L,'!o'):
   for u in (0,1):
    b='if (%s) return 2; *o = 0; if (%s) return 5; if (i >= g_015346b8_.m_20%sj >= g_015346b8_.m_24) return 2; C16* c = &g_015346b8_.m_12[i * g_015346b8_.m_24 + j]; *o = c; %s'%(nl,x,' || ' if u else ') return 2; if (',t)
    z=H+'u32 f(u32 i, u32 j, C16** o) { %s }\n// as ._Z1fjjPP3C16 00a41f6c\n'%b
    V+=[z]+forms(z)
V=list(dict.fromkeys(V)); print(len(V)); go2('00a41f6c',V,['-O2'],'u2',500)
V=[]
for lp in ('u32 m = g_015346b8_.m_24; for (u32 k = 0; k < m; k++) o[k] = s[k];','for (u32 k = 0, m = g_015346b8_.m_24; k < m; k++) *o++ = *s++;','u32 m = g_015346b8_.m_24; while (m--) *o++ = *s++;','u32 m = g_015346b8_.m_24; for (u32 k = m; k > 0; k--) *o++ = *s++;','int m = g_015346b8_.m_24; for (int k = 0; k != m; k++) o[k] = s[k];','const u32 m = g_015346b8_.m_24; for (u32 k = 0; k != m; k++) o[k] = s[k];'):
 for x in ('g_015346b8_.m_8 != 1 || !g_015346b8_.m_12 || !g_015346b8_.m_16 || !g_015346b8_.m_28',):
  for c in ('i >= g_015346b8_.m_20 || !o || g_015346b8_.m_24 > n','i >= g_015346b8_.m_20 || __builtin_expect(!o, 0) || g_015346b8_.m_24 > n'):
   for ix in ('g_015346b8_.m_24 * i','i * g_015346b8_.m_24'):
    z=H+'u32 f(u32 i, u32* o, u32 n) { if (%s) return 5; if (%s) return 2; u32* s = &g_015346b8_.m_28[%s]; %s return 0; }\n// as ._Z1fjPjj 00a42010\n'%(x,c,ix,lp); V+=[z]+forms(z)
V=list(dict.fromkeys(V)); print(len(V)); go2('00a42010',V,['-O2'],'u2',700)
