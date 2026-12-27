import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
V=[]
for vt in ('u32','char*'):
 df = 'char* b; u32 x4; char* e; char* w; u32 x16; char** rp; u32 x24; char* rc; u32 busy, sz;' if vt!='u32' else 'u32 b, x4, e, w, x16; u32* rp; u32 x24, rc, busy, sz;'
 c = '(u32)(%s - %s)' if vt!='u32' else '%s - %s'
 T1='VT ta(u32 n) { if (E_W > n) { if (w >= rc || RC_W > n) return w; } else if (w >= rc) { if (RC_B > n) { w = b; return w; } } else if (RC_W > n) return w; return 0; }'
 T2='VT ta(u32 n) { if (E_W > n) { if (w < rc && RC_W <= n) return 0; return w; } if (w >= rc) { if (RC_B > n) { w = b; return b; } return 0; } if (RC_W > n) return w; return 0; }'
 T3='VT ta(u32 n) { if (E_W <= n) { if (w < rc) { if (RC_W > n) return w; } else { if (RC_B > n) { w = b; return w; } } } else { if (w >= rc || RC_W > n) return w; } return 0; }'
 T4='VT ta(u32 n) { VT p = 0; if (E_W > n) { if (w >= rc || RC_W > n) p = w; } else if (w < rc) { if (RC_W > n) p = w; } else if (RC_B > n) { w = b; p = b; } return p; }'
 T5='VT ta(u32 n) { VT q = w; VT r = rc; if (e - q > n) { if (q >= r || r - q > n) return q; } else if (q < r) { if (r - q > n) return q; } else if (r - b > n) { w = b; return b; } return 0; }'
 for t in (T1,T2,T3,T4,T5):
  t=t.replace('VT',vt).replace('E_W',c%('e','w')).replace('RC_W',c%('rc','w')).replace('RC_B',c%('rc','b'))
  for tk in ('void* tk(VT p, u32 n) { busy = 1; sz = n; return (void*)p; }','void* tk(VT p, u32 n) { sz = n; busy = 1; return (void*)p; }'):
   for m in ('if (r->busy) __asm__ volatile ("tw 31,1,1"); VT p = r->ta(n); if (p) return r->tk(p, n); r->rf(); p = r->ta(n); if (p) return r->tk(p, n); r->rf(); return 0;',
    'if (r->busy) __asm__ volatile ("tw 31,1,1"); VT p = r->ta(n); if (!p) { r->rf(); p = r->ta(n); if (!p) { r->rf(); return 0; } } return r->tk(p, n);',
    'if (r->busy) __asm__ volatile ("tw 31,1,1"); VT p = r->ta(n); if (!p) { r->rf(); p = r->ta(n); } if (!p) { r->rf(); return 0; } return r->tk(p, n);'):
     V.append('#include "wkc2.h"\nstruct R { '+df+' void rf() { rc = *rp; } '+t+' '+tk.replace('VT',vt)+' };\nvoid* f(R* r, u32 n) { '+m.replace('VT',vt)+' }\n// as ._Z1fP1Rj 00b3f180\n')
go('00b3f180',V)
