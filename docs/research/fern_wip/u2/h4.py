exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
U=lambda n,a: stub('u32','stub_'+n,a)
IN=stub('int','stub_00a3ca28','Dv*'); D0=stub('void','stub_00a3d0cc','u32, int, int')
C70=stub('u32','stub_00a3ca70','Dv*, int*')
Z=('__builtin_memset(o, 0, 4);','*(char**)o = 0;','*(volatile int*)o = 0;')
MA='struct Ma { int v; } __attribute__((may_alias));\n'
Z=Z+('((Ma*)o)->v = 0;',)
for ot,om in (('int*','Pi'),('u32*','Pj'),('void**','PPv')):
 O=[(MA+DV+FT(48,'int, '+ot)+IN+C70,z+' if (!stub_00a3ca28(d)) return 2; if (!d->m_32 && !d->m_12) { int n = 0; u32 r = stub_00a3ca70(d, &n); if (r) return r; if (!n) { *o = 0; return 0; } d->m_32 = 1; } return g_0153165c_->m_f(d->m_8, o);') for z in Z]
 go('00a3cc9c','Dv* d, %s o'%ot,'P2Dv'+om,O,'u32')
O=[(MA+DV+FT(44,'int, int*, void*, void*')+IN+D0.replace('u32, int','int, int'),z+b) for z in Z for b in (' if (!stub_00a3ca28(d)) return 2; if (d->m_12 != 3) return 50005; u32 r = g_0153165c_->m_f(d->m_8, o, x, y); if (r == 0 && *o) stub_00a3d0cc(0, 28, 0); return r;',)]
go('00a3d134','Dv* d, int* o, void* x, void* y','P2DvPiPvS2_',O,'u32')
O=[(MA+DV+FT(24,'int, void*, u32*')+IN+D0+C70,z+' if (!stub_00a3ca28(d)) return 2; if (d->m_12 != 0 && d->m_12 != 2) return 50005; if (!d->m_32 && !d->m_12) { int n = 0; u32 r = stub_00a3ca70(d, &n); if (r) return r; if (!n) { *o = 0; return 0; } d->m_32 = 1; } u32 r = g_0153165c_->m_f(d->m_8, a, o); if (r) return r; stub_00a3d0cc(*o, 0, 40); return 0;') for z in Z]
go('00a3d91c','Dv* d, void* a, u32* o','P2DvPvPj',O,'u32')
O=[]
for z in ('*o = 0;','__builtin_memset(o, 0, 4);'):
 for i,c in ((IN,'d'),(IN.replace('Dv*','u32'),'(u32)d')):
  for b in ('if (!o) return 2; Z if (!c) return 2; if (!stub_00a3ca28(D)) return 2; if (d->m_12 != 1) return 50005; u32 r = g_0153165c_->m_f(d->m_8, a, b, c, e, o); if (r) return r; stub_00a3d0cc(0, *o, 28); return r;','u32 r = 2; if (o) { Z if (c && stub_00a3ca28(D)) { r = 50005; if (d->m_12 == 1) { r = g_0153165c_->m_f(d->m_8, a, b, c, e, o); if (r == 0) stub_00a3d0cc(0, *o, 28); } } } return r;','u32 r; if (!o) return 2; Z if (!c || !stub_00a3ca28(D)) return 2; r = 50005; if (d->m_12 == 1) { r = g_0153165c_->m_f(d->m_8, a, b, c, e, o); if (r == 0) stub_00a3d0cc(0, *o, 28); } return r;'):
   O.append((DV+FT(40,'int, void*, void*, void*, void*, int*')+i+stub('void','stub_00a3d0cc','int, int, int'),b.replace('Z',z).replace('D)',c+')')))
go('00a3d320','Dv* d, void* a, void* b, void* c, void* e, int* o','P2DvPvS1_S1_S1_Pi',O,'u32')
# serializers
ST='struct St { u32 m_0; int m_4; u32 m_8; u32 m_12; int m_16; int m_20; int m_24; };\n'
CK='static inline int ck(St* s, u32 n) { if (s->m_0 != 0xABCDBCBA) return 5; if (s->m_24) return s->m_24; if (s->m_8 <= s->m_12) return 2; if (!s->m_12) return 2; if (s->m_8 - s->m_12 < n) return 8; return 0; }\n'
MC='#define ER(x) { s->m_24 = x; return 0; }\n'
for a,fa,fb,t,n in (('00a4163c','fn_00a40210','fn_00a40248','int',4),('00a4176c','fn_00a40158','fn_00a4017c','s16',2),('00a4189c','fn_00a400d0','fn_00a400ec','s8',1)):
 O=[]
 X='extern "C" { int %s(void*, int); int %s(const void*, void*); }\n'%(fa,fb)
 ch=CK if n>1 else CK.replace('if (s->m_8 - s->m_12 < n) return 8; ','')
 P0='if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (s->m_8 <= s->m_12) ER(2) if (!s->m_12) ER(2) '+('if (s->m_8 - s->m_12 < %d) ER(8) '%n if n>1 else '')
 for b in ('int e = ck(s, %d); if (e) { s->m_24 = e; return 0; } int r = -1; switch (s->m_16) { case 1: r = A((void*)s->m_12, *v); break; case 2: r = B((void*)s->m_12, v); break; } if (r) { s->m_24 = 0; return 0; } s->m_12 += %d; return 1;'%(n,n),P0+'int r = -1; if (s->m_16 == 1) r = A((void*)s->m_12, *v); else if (s->m_16 == 2) r = B((void*)s->m_12, v); if (r) ER(0) s->m_12 += %d; return 1;'%n,P0+'int r; if (s->m_16 == 1) r = A((void*)s->m_12, *v); else if (s->m_16 == 2) r = B((void*)s->m_12, v); else ER(0) if (r) ER(0) s->m_12 += %d; return 1;'%n,'int e = ck(s, %d); int ok = 0; if (e == 0) { int r = -1; switch (s->m_16) { case 1: r = A((void*)s->m_12, *v); break; case 2: r = B((void*)s->m_12, v); break; } if (r == 0) { s->m_12 += %d; ok = 1; } } if (!ok) s->m_24 = e; return ok;'%(n,n)):
   O.append((ST+MC+X+ch,b.replace('A(',fa+'(').replace('B(',fb+'(')))
 for rt in ('u32','bool'): go(a,'St* s, %s* v'%t,'P2StP'+{'int':'i','s16':'s','s8':'a'}[t],O,rt)
