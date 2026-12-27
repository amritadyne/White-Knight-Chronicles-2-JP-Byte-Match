import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/m.py').read().split("T={'TT'")[0])
H=H.replace("extern const Tf g_y;","struct By16 { char c[16]; } ; struct By17 { char c[17]; };\nextern const Tf g_y; extern \"C\" int fn_00bcdc70(const void*, const void*); extern \"C\" void* fn_00bc8af0(void*, const void*, u32);extern \"C\" { int fn_00a2c72c(void*); void* fn_0000; }\n").replace('void* fn_0000;','')
H0=H
def mk1(a,bodies): 
    O=[]
    for b in bodies:
        O.append(H+'int f(void* a, int b, int c, Rq* p) { %s }\n// as ._Z1fPviiP2Rq %s\n'%(b,a))
    go(a,O)
O=[]
for dd in ['u32 t[1]; Ob* d; Ob* e = 0;','u32 t; Ob* d; Ob* e = 0;','u32 t; Ob* d; Ob* e; e = 0;']:
  A='t' if 't[1]' in dd else '&t'
  for b in ['if (p->m_24 == 0) { int r = fn_00a59fdc(a, %s, &d, &e, 1); if (r == 0) { r = -11; if (e) { *(char*)e = 0; e->m_20 &= 0x7fffffff; goto o; } } p->m_24 = r; } o:',
            'if (p->m_24 == 0) { int r = fn_00a59fdc(a, %s, &d, &e, 1); if (r == 0 && e == 0) r = -11; if (r == 0) { *(char*)e = 0; e->m_20 &= 0x7fffffff; } else p->m_24 = r; }',
            'if (p->m_24 == 0) { int r = fn_00a59fdc(a, %s, &d, &e, 1); if (r == 0) { if (e) { *(char*)e = r; e->m_20 &= 0x7fffffff; } else r = -11; } if (r) p->m_24 = r; }']:
    O.append(dd+' '+b%A+' g_y.f(a, p, p, (char*)p + 24, 1, 0); return 28;')
mk1('00a6bd20',O)
O=[]
for dd in ['u32 t; Ob* d; Ob* e = 0;','u32 t; Ob* d; Ob* e;']:
  for cp in ['*(By17*)e = *(By17*)&p->m_28;','fn_00bc8580(e, &p->m_28, 17);','__builtin_memcpy(e, &p->m_28, 17);','char* w = (char*)e; const char* v = (char*)&p->m_28; for (int i = 0; i < 17; i++) w[i] = v[i];']:
    O.append(dd+' if (p->m_24 == 0) { if (fn_00a59fdc(a, &t, &d, &e, 0) != 0 || e == 0) return -1; '+cp+' } g_y.f(a, p, p, (char*)p + 24, 1, 0); return 48;')
    O.append(dd+' int r = 48; if (p->m_24 == 0) { r = -1; if (fn_00a59fdc(a, &t, &d, &e, 0) != 0 || e == 0) goto o; '+cp+' } g_y.f(a, p, p, (char*)p + 24, 1, 0); r = 48; o: return r;')
mk1('00a6beac',O)
O=[]
for s in ['static const char s[] = "";']:
  for bb in ['struct Bq { u32 z[6]; int m_24; u32 x[200]; char m_828[132]; } s; fn_00bc80a0(&s, 0, 960); fn_00bc8580(&s, p, 960); if (p->m_28 & 0x200) { if (fn_00bcdc70((char*)p + 21, "a") != 0) s.m_24 = -966; else fn_00bc8af0(s.m_828, "a" + 21, 128); } g_y.f(a, &s, &s, &s.m_24, ((s8*)p)[956], 0); return 0;']:
    O.append(bb)
mk1('00a6c004',O)
O=[]
for off,cb,k,ret in ((14,100,0,228),):pass
def two(a,o56,o100,ret):
    P='((u32*)p)'
    O=[]
    pa='void w(void* a, Rq* p) {}'
    S_='Ob* d = 0; Ob* e = 0; u32 t; fn_00a59fdc(a, &t, &d, &e, 0); e->m_100 = '+P+'[%d]; if ('%(o56+1)+P+'[%d] != 5 && e) e->m_148 = 0; g_y.f(a, p, p, (char*)p + 24, 1, 0);'%o56
    pre='int r; if (p->m_24 == 0) { r = fn_00a2c72c((char*)p + %d); if (r == 0) fn_00a5a668((char*)p + %d); else p->m_24 = r; } '%(o100,o100)
    return [pre+S_+' return %d;'%ret, S_.split(' fn_')[0]+' '+pre+' fn_'+S_.split(' fn_',1)[1]+' return %d;'%ret]
mk1('00a6c614',two('',14,100,228)); mk1('00a6c860',two('',6,68,196))
