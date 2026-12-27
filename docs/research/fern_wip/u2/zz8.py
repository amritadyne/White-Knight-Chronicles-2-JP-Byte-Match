exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h0='struct Th { int z; Th* m_4; %sint m_8; char y[6]; %ss16 m_18; char x[3]; u8 m_23; int w; %s m_28; int m_32; }; struct Gg { int z[2]; Th* m_8; }; extern "C" { extern Gg g_01534a84_[]; Th* fn_00a799c0(int, const char*); }\n'+stub('void','stub_00a92520','')+stub('void','stub_00a91634','')
for v1 in ('','volatile '):
 for v2 in ('',):
  for ov in ('((lo <= a && hi > a) || (lo >= a && e > lo)) && q->m_23','(lo <= a && a < hi || lo >= a && lo < e) && q->m_23 != 0'):
   for l in ('for (Th* q = g_01534a84_->m_8; q->m_8 >= 0; q = q->m_4) { if (t != q && t->m_18 != q->m_8) { int a = q->m_28, e = a + q->m_32; if (%s) { r = 0; goto dn; } } }','Th* q = g_01534a84_->m_8; while (q->m_8 >= 0) { if (t != q && t->m_18 != q->m_8) { int a = q->m_28; int e = a + q->m_32; if (%s) { r = 0; goto dn; } } q = q->m_4; }','for (Th* q = g_01534a84_->m_8; q->m_8 >= 0; q = q->m_4) { if (t == q || t->m_18 == q->m_8) continue; int a = q->m_28, e = a + q->m_32; if (%s) { r = 0; goto dn; } }'):
    for pt in ('int',):
     O.append((h0%(v1,v2,pt),'Th* t = fn_00a799c0(k, "PollUsing"); int r = 0; if (t) { int lo = t->m_28, hi = lo + t->m_32; stub_00a92520(); %s r = 1; t->m_23 = 1; dn: stub_00a91634(); } return r;'%(l%ov)))
A('00a7a020','int k','i',O,'int',1100)
O=[]
ST='struct St { u32 m_0; int m_4; u32 m_8; char* m_12; int m_16; int m_20; int m_24; };\n'
h=ST+'struct Er { int a, b; }; struct Ls { int m_0; Er* m_4; }; struct Dd { %s a; u32 b; }; extern "C" u32 fn_00a4163c(St*, int*);\n%s'
IN='static inline void ser(St* s, Er* e) { fn_00a4163c(s, &e->b); fn_00a4163c(s, &e->a); }\n'
for lp in ('while (p->m_0 > i) { fn_00a4163c(s, &p->m_4[i].b); fn_00a4163c(s, &p->m_4[i].a); i++; }','for (; i < p->m_0; ++i) { fn_00a4163c(s, &p->m_4[i].b); fn_00a4163c(s, &p->m_4[i].a); }','do { fn_00a4163c(s, &p->m_4[i].b); fn_00a4163c(s, &p->m_4[i].a); } while (p->m_0 > ++i);','do { fn_00a4163c(s, &p->m_4[i].b); fn_00a4163c(s, &p->m_4[i].a); i++; } while (p->m_0 > i);','do { fn_00a4163c(s, &p->m_4[i].b); fn_00a4163c(s, &p->m_4[i].a); } while (i++ + 1 < p->m_0);','for (; i < p->m_0; ++i) ser(s, &p->m_4[i]);'):
 for z in ('t += i * 8;','t += i * sizeof(Er);','t = t + (i << 3);','t += 8 * i;'):
  for it in ('int i = 0;','s32 i = 0;')[:1]:
   O.append((h%('u32',IN),'u32 b = d->a; Ls* p = (Ls*)b; u32 n = d->b; fn_00a4163c(s, &p->m_0); u32 t = 4; if (p->m_0 > 0) { if (s->m_16 == 2) { t = b + 8; p->m_4 = (Er*)t; } %s %s %s } else if (s->m_16 == 2) p->m_4 = 0; if (b + n < t) s->m_24 = 1;'%(it,lp,z)))
A('00a6646c','St* s, Dd* d','P2StP2Dd',O,'void',900)
