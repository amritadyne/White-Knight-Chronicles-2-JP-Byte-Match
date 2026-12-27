exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
for rt in ('u16','int'):
 h='struct Pq { int a, b; }; struct Bt { int z; int m_4; int y; u32 m_12; }; struct Vt { int z[2]; void (*m_8)(Pq*, int, u16, int); }; extern "C" { extern Vt g_01354810_; }\n'+stub(rt,'stub_00a64d6c','Bt*')+stub('int','stub_00a654c8','Bt*, u64')
 for b in ('if (!b) return -21; u16 k; while ((k = stub_00a64d6c(b)) != 0xffff && b->m_12) { Pq i; g_01354810_.m_8(&i, b->m_4, k, 0); if (!stub_00a654c8(b, *(u64*)&i)) return -21; b->m_12 &= ~(1 << k); } return 0;',
 'if (!b) return -21; for (;;) { u16 k = stub_00a64d6c(b); if (k == 0xffff || !b->m_12) return 0; Pq i; g_01354810_.m_8(&i, b->m_4, k, 0); if (!stub_00a654c8(b, *(u64*)&i)) return -21; b->m_12 &= ~(1 << k); }',
 'if (!b) return -21; int k; while ((u16)(k = stub_00a64d6c(b)) != 0xffff && b->m_12) { Pq i; g_01354810_.m_8(&i, b->m_4, k, 0); if (!stub_00a654c8(b, *(u64*)&i)) return -21; b->m_12 &= ~(1 << (u16)k); } return 0;'):
  O.append((h,b)); O.append((h,b.replace('(u16)k)','k)')))
A('00a656a0','Bt* b','P2Bt',O,'int',700)
O=[]
h='struct Nd { u16 m_0; int m_4; void* m_8; int m_12; void* m_16; void* m_20; }; struct Rs { void* m_0; u16 m_4; Nd** m_8; u32 m_12; };\n'+stub('int','stub_00a3fdbc','void**, u32')
for it in ('u16 n = sz / 4;','u16 n = sz >> 2;'):
 for ls in ('for (u16 i = 0; i < n; i++) { Nd* e = v[i]; if (!e || e->m_0 != i || !e->m_20 || !e->m_16 || !e->m_8) return 0; m |= 1 << i; }','for (u16 i = 0; i < n; i++) { if (!v[i] || v[i]->m_0 != i || !v[i]->m_20 || !v[i]->m_16 || !v[i]->m_8) return 0; m |= 1 << i; }'):
  for q in ('u32 m = 0;','int m = 0;'):
   O.append((h,'if (!v) return 0; %s if (!n) return 0; %s %s void* p __attribute__((aligned(16))); stub_00a3fdbc(&p, 16); Rs* r = (Rs*)p; r->m_0 = a; r->m_8 = v; r->m_4 = n; r->m_12 = m; return r;'%(it,q,ls)))
A('00a65ee8','void* a, Nd** v, u32 sz','PvPP2Ndj',O,'Rs*',900)
ST='struct St { u32 m_0; int m_4; u32 m_8; char* m_12; int m_16; int m_20; int m_24; };\n'
O=[]
for pt in ('u32','Ls*'):
 h=ST+'struct Er { int a, b; }; struct Ls { int m_0; Er* m_4; }; struct Dd { Ls* a; u32 b; }; extern "C" u32 fn_00a4163c(St*, int*);\n'
 for lp in ('for (i = 0; i < p->m_0; i++) { fn_00a4163c(s, &p->m_4[i].b); fn_00a4163c(s, &p->m_4[i].a); } t += i * 8;','for (i = 0; i < p->m_0; i++) { Er* e = &p->m_4[i]; fn_00a4163c(s, &e->b); fn_00a4163c(s, &p->m_4[i].a); } t += i * 8;'):
  for z in ('if ((u32)p + n < t) s->m_24 = 1;',):
   O.append((h,'Ls* p = d->a; u32 n = d->b; fn_00a4163c(s, &p->m_0); u32 t = 4; if (p->m_0 > 0) { int i; if (s->m_16 == 2) { t = (u32)(p + 1); p->m_4 = (Er*)t; } %s } else if (s->m_16 == 2) p->m_4 = 0; %s'%(lp,z)))
A('00a6646c','St* s, Dd* d','P2StP2Dd',O,'void',900)
O=[]
h=ST+'struct Ls { char m_0[21]; char m_21[19]; int m_40; char* m_44; }; struct Dd { Ls* a; u32 b; }; extern "C" { u32 fn_00a4163c(St*, int*); u32 fn_00a41278(St*, void*, u32); }\n'
O=[(h,'Ls* p = d->a; u32 n = d->b; u32 t = 0; fn_00a41278(s, p->m_0, 21); fn_00a41278(s, p->m_21, 17); fn_00a4163c(s, &p->m_40); if (s->m_16 == 2) { t = (u32)(p + 1); p->m_44 = (char*)t; } fn_00a41278(s, p->m_44, p->m_40); if (s->m_16 == 2) { t += p->m_40; *(char*)t = 0; } if ((u32)p + n < t) s->m_24 = 1;'),
(h,'Ls* p = d->a; u32 n = d->b; char* t = 0; fn_00a41278(s, p->m_0, 21); fn_00a41278(s, p->m_21, 17); fn_00a4163c(s, &p->m_40); if (s->m_16 == 2) { t = (char*)(p + 1); p->m_44 = t; } fn_00a41278(s, p->m_44, p->m_40); if (s->m_16 == 2) { t += p->m_40; *t = 0; } if ((char*)p + n < t) s->m_24 = 1;')]
A('00a67f50','St* s, Dd* d','P2StP2Dd',O,'void',900)
O=[]
h='struct Rd { %s m_0; u32 m_4; };\n'
for pt in ('char*','u32'):
 H=h%pt+stub('int','stub_00a4045c','const void*, u16*'); c='(const void*)' if pt=='u32' else ''
 for l in ('if (stub_00a4045c(%s(r->m_0 + 2), &b)) return -1; n = b; break;'%c,):
  for z in ('if (o + 2 + n > r->m_4) return -1; return n;','if (n + (o + 2) > r->m_4) return -1; return n;','if (o + 2 + n <= r->m_4) return n; return -1;'):
   for nt in ('int','u32'):
    O.append((H,'if (!r || !r->m_0 || !r->m_4 || r->m_4 <= o) return -1; u16 b; if (stub_00a4045c(%s(r->m_0 + o), &b)) return -1; %s n; switch (b >> 12) { case 0: case 1: n = 1; break; case 4: case 5: n = 2; break; case 8: case 9: n = 4; break; case 12: case 13: n = 8; break; case 2: case 3: case 6: case 7: case 10: case 11: case 14: case 15: %s default: return -1; } %s'%(c,nt,l,z)))
A('00a76bd8','Rd* r, u32 o','P2Rdj',O,'int',900)
O=[]
h='struct Th { int z; Th* m_4; int m_8; char y[6]; s16 m_18; char x[3]; u8 m_23; int w; int m_28; int m_32; }; struct Gg { int z[2]; Th* m_8; }; extern "C" { extern Gg g_01534a84_[]; Th* fn_00a799c0(int, const char*); }\n'+stub('void','stub_00a92520','')+stub('void','stub_00a91634','')
for ov in ('((lo <= a && hi > a) || (lo >= a && e > lo)) && q->m_23','((lo >= a && lo < e) || (lo <= a && a < hi)) && q->m_23'):
 for it in ('int','u32'):
  for l in ('for (Th* q = g_01534a84_->m_8; q->m_8 >= 0; q = q->m_4) { if (t != q && t->m_18 != q->m_8) { %s a = q->m_28, e = a + q->m_32; if (%s) { r = 0; goto dn; } } }','for (Th* q = g_01534a84_->m_8; q->m_8 >= 0; q = q->m_4) { if (t == q) continue; if (t->m_18 == q->m_8) continue; %s a = q->m_28, e = a + q->m_32; if (%s) { r = 0; goto dn; } }'):
   O.append((h,'Th* t = fn_00a799c0(k, "PollUsing"); int r = 0; if (t) { %s lo = t->m_28, hi = lo + t->m_32; stub_00a92520(); %s t->m_23 = 1; r = 1; dn: stub_00a91634(); } return r;'%(it,l%(it,ov))))
A('00a7a020','int k','i',O,'int',900)
