from j2 import *
import re
F.clear()
KK='struct E { int a, b, c, d; %s };\nstruct K { int z[15]; };\nstruct Kt2 { int z; K k[32]; K* at(u32 i) { if (i > 31) __asm__ volatile ("tw 31,1,1"); return %s; } };\nextern "C" { extern Kt2 gk; u32 fn_00b31d50(K*); u32 fn_00b31d7c(K*, E*, u32, int); }\nstruct Bu { E* p; u32 n; Bu(u32 m) : p((E*)fn_00b2e4dc(m * sizeof(E), 16)), n(m) {} ~Bu() { fn_00b2e380(p, n * sizeof(E)); } };\nu32 f(u32 i, E* o, u32 mx) { K* k = gk.at(i); u32 n = fn_00b31d50(k) + 16; %s }'
A0='E* b = (E*)fn_00b2e4dc(n * sizeof(E), 16); u32 m = fn_00b31d7c(k, b, n, 0); '
FR='fn_00b2e380(b, n * sizeof(E));'
for ix in ('k + i','&k[i]','(K*)((u32)k + i * sizeof(K))'):
  for b in (A0+'E* p = b; for (u32 j = 0; j < m; j++, p++, o++) { if (j == mx) { '+FR+' return j; } *o = *p; } '+FR+' return m;',
            A0+'E* p = b; u32 j = 0; while (j < m) { if (j == mx) { m = j; break; } *o++ = *p++; ++j; } '+FR+' return m;',
            A0+'E* p = b; for (u32 j = 0; j < m; ++j) { if (j == mx) { '+FR+' return mx; } *o++ = *p++; } '+FR+' return m;',
            A0+'for (u32 j = 0; j < m; ++j) { if (j == mx) { '+FR+' return j; } o[j] = b[j]; } '+FR+' return m;',
            'Bu b(n); u32 m = fn_00b31d7c(k, b.p, n, 0); for (u32 j = 0; j < m; ++j) { if (j == mx) return j; o[j] = b.p[j]; } return m;',
            'Bu b(n); u32 m = fn_00b31d7c(k, b.p, n, 0); E* p = b.p; for (u32 j = 0; j < m; ++j) { if (j == mx) return j; *o++ = *p++; } return m;'):
    ad('00b2e890','._Z1fjP1Ej',KK%('',ix,b))
if __name__=='__main__': main()
