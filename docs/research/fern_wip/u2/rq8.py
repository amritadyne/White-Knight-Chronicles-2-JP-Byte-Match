from rp1 import *
import itertools
s=open('/home/user/land/src/game/o3_00b38f14.cpp').read().replace('_00b38f14','').replace('__asm__(".text\\n\\tnop\\n");','')
H=s[:s.index('N* f(Lp* p)')]+'#define TR __asm__ volatile ("tw 31,1,1");\nstatic inline void CK(bool b) { if (!b) TR }\n'
V=[];N=[]
B='''struct Cm { u32 a, end, cur; };
struct Bk { Bk* nx; char z[60]; u32 m_64; void* m_68; u8 m_72; char y[55]; char d[4]; };
extern "C" { void fn_00b3254c(Bk*, void*, u32, int); int fn_00bcdf50(Cm*, u32); u32* fn_00bcdf60(); int fn_01058cc8(const void*, u32*); void fn_00ae3564(Cm*, u32); void fn_00ae33f8(Cm*); }
extern Cm* g_015502b0_;
struct Pl { bool m_0, m_1, m_2; void* m_4; u32 m_8; Bk* m_12; u32 m_16; char z[172]; Lp m_192; };
'''
for e in ('CK(!p->m_2 && p->m_12 == 0);','if (!p->m_2 && !p->m_12) ; else TR'):
 for sz in ('u32 sz = n - 128; if (k && sz > 24576) sz = 24576;','u32 sz = n - 128; if (k) sz = sz > 24576 ? 24576 : sz;'):
  for kt in ('u32 k','bool k','int k'):
   for lab in ('void* l = fn_00bcdf60(); r->m_68 = l; u32 o; fn_01058cc8(l, &o); fn_00ae3564(g_015502b0_, o);','u32 o; r->m_68 = fn_00bcdf60(); fn_01058cc8(r->m_68, &o); fn_00ae3564(g_015502b0_, o);'):
    for sg in ('Pl* p','volatile Pl* p_c'):
     b='%s Bk* r = (Bk*)p->m_192.get(); u32 n = p->m_192.v; %s fn_00b3254c(r, r->d, sz, 0); r->m_72 = k; Cm* g = g_015502b0_; if (g->end - g->cur <= 31) fn_00bcdf50(g, 48); %s fn_01058cc8(fn_00bcdf60(), &r->m_64); fn_00ae33f8(g_015502b0_); p->m_2 = 1; p->m_12 = r; p->m_16 = n; return r;'%(e,sz,lab)
     V.append(H+B+'Bk* f(%s, %s) { %s%s }\n// as ._Z1fP%s2Pl%s 00b3d44c\n'%(sg,kt,'Pl* p = (Pl*)p_c; ' if '_c' in sg else '',b,'V' if 'vol' in sg else '',{'u':'j','b':'b','i':'i'}[kt[0]])); N.append((e,kt,sg[:3]))
go('00b3d44c',V)
V2=[]
for v in V[:8]:
    for a,b in (('Bk* r = (Bk*)p->m_192.get(); u32 n = p->m_192.v;','Lp* q = &p->m_192; Bk* r = (Bk*)q->get(); u32 n = q->v;'),('Bk* r = (Bk*)p->m_192.get(); u32 n = p->m_192.v;','u32 n; Bk* r = (Bk*)p->m_192.gn(&n);'),('Bk* r = (Bk*)p->m_192.get(); u32 n = p->m_192.v;','Bk* r = (Bk*)p->m_192.get(); u32 n = p->m_192.sz();')):
      for c in (('p->m_2 = 1; p->m_12 = r; p->m_16 = n;','p->m_2 = 1; p->m_12 = r; p->m_16 = n;'),('p->m_2 = 1; p->m_12 = r; p->m_16 = n;','p->m_12 = r; p->m_16 = n; p->m_2 = 1;')):
        V2.append(v.replace(a,b).replace(*c).replace('struct Lp { u32 v, c;','struct Lp { u32 sz() const { return v; } N* gn(u32* o) { N* r = get(); *o = v; return r; } u32 v, c;'))
go('00b3d44c',V2)
