exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
LE='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\nstatic inline int bs(int x) { return ((x >> 24) & 0xff) | ((x >> 8) & 0xff00) | ((x << 8) & 0xff0000) | (x << 24); }\nstatic inline int bu(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
# GetWaveMarkerInfo
O=[]
H=LE+'struct Mi { int a, b, c; }; struct Wm { int a, b, c; char z[8]; }; struct Me { int z[2]; int m_8, m_12; }; struct Rs { char z[20]; u32 m_20; char z1[16]; struct Mh* m_40; int m_44; int m_48; }; struct Mh { char z[8]; int m_8[1]; }; extern "C" Rs* fn_00a93b0c(int, const char*);\n'
for sw in ('le','bs','bu'):
 for gu in ('if (!s || !s->m_40 || i < 0 || s->m_48 - 1 < i || j < 0) return 0;','if (!s) return 0; if (!s->m_40 || i < 0 || i > s->m_48 - 1 || j < 0) return 0;','if (s == 0) return 0; Mh* h = s->m_40; if (h == 0 || i < 0 || i > s->m_48 - 1 || j < 0) return 0;'):
  for hd in ('s->m_40','((Mh*)((u32)s->m_40))'):
   for a in ('const Mi* m = (const Mi*)(s->m_20 + (u32)SW(H->m_8[i * 2 + 1]) + j * 12); o->a = s->m_20 + SW(m->a); o->b = SW(m->b); o->c = SW(m->c); return 1;','const Mi* m = &((const Mi*)(s->m_20 + (u32)SW(H->m_8[i * 2 + 1])))[j]; o->b = SW(m->b); o->a = s->m_20 + SW(m->a); o->c = SW(m->c); return 1;'):
    O.append((H,('Rs* s = fn_00a93b0c(id, "GetWaveMarkerInfo"); '+gu+' if ((int)SW(H->m_8[i * 2]) - 1 < j) return 0; '+a.replace('; ','; if (!o) return 1; ',1)).replace('SW',sw).replace('H->',hd+'->')))
G('00a93d88','int id, int i, int j, Mi* o','iiiP2Mi',O,'int',w=900)
# GetWaveInfo
H=LE+'struct Wi { int m_0, m_4, m_8, m_12, m_16, m_20, m_24, m_28, m_32; }; struct Wv { char z[8]; s8 m_8, m_9; int m_12, m_16, m_20, z2, m_28, m_32, m_36, m_40, m_44, m_48, z3; }; struct Wh { char z[8]; Wv v[1]; }; struct Rs { char z[36]; Wh* m_36; int m_40, m_44; int m_48; }; extern "C" Rs* fn_00a93b0c(int, const char*);\n'
H=H.replace('struct Wv { char z[8];','struct Wv { char z[8];').replace('m_44, m_48, z3; }','m_44, m_48, z3; }')
O=[]
for sw in ('le','bs','bu'):
 for gu in ('if (!s || !s->m_36 || i < 0 || s->m_48 - 1 < i) return 0; if (!o) return 1;','if (s && s->m_36 && i >= 0 && i <= s->m_48 - 1) { if (o) {','if (!s) return 0; Wh* h = s->m_36; if (!h || i < 0 || i > s->m_48 - 1) return 0; if (!o) return 1;'):
  for m16 in ('if ((int)SW(w->m_36) < 0) o->m_16 = -1; else o->m_16 = SW(w->m_36) - SW(w->m_28); if ((int)SW(w->m_36) < 0) ; o->m_12 = SW(w->m_40) - SW(w->m_28);','int e = SW(w->m_36); if (e >= 0) { o->m_16 = e - SW(w->m_28); o->m_12 = SW(w->m_40) - SW(w->m_28); } else { o->m_16 = -1; o->m_12 = SW(w->m_32) - SW(w->m_28); }','int e = SW(w->m_36); int f; if (e < 0) { o->m_16 = -1; f = w->m_32; } else { o->m_16 = e - SW(w->m_28); f = w->m_40; } o->m_12 = SW(f) - SW(w->m_28);'):
   for tl in ('if (o->m_0 != 4 && o->m_0 != 6) o->m_32 = SW(w->m_44) * w->m_9; else o->m_32 = SW(w->m_44); return 1;','if (o->m_0 == 4 || o->m_0 == 6) o->m_32 = SW(w->m_44); else o->m_32 = SW(w->m_44) * w->m_9; return 1;'):
    b='Rs* s = fn_00a93b0c(id, "GetWaveInfo"); '+gu+' const Wv* w = &s->m_36->v[i]; o->m_0 = w->m_8; o->m_4 = w->m_9; o->m_8 = SW(w->m_12); '+m16+' o->m_20 = SW(w->m_16); o->m_24 = SW(w->m_20); o->m_28 = SW(w->m_48); '+tl
    if '{ if (o) {' in gu: b+=' } return 1; } return 0;'
    
    for w in ('Wv* w = (Wv*)(s->m_36 + 1) + i','Wv* w = &((Wv*)(s->m_36 + 1))[i]','Wv* w = wv(s->m_36) + i','Wv* w = wx(s->m_36, i)','Wv* w = wy(s->m_36, i)','Wv* w = s->m_36->get(i)','Wv* w = (Wv*)((char*)(s->m_36 + 1) + i * 56)'):
     O.append((H.replace('struct Wh { char z[8]; Wv v[1]; };','struct Wh { int a, b; Wv* get(int i) { return (Wv*)(this + 1) + i; } };\nstatic inline Wv* wv(Wh* h) { return (Wv*)(h + 1); } static inline Wv* wx(Wh* h, int i) { Wv* v = (Wv*)(h + 1); return &v[i]; } static inline Wv* wy(void* h, int i) { return (Wv*)((u32)h + 8) + i; }\n'),b.replace('SW',sw).replace('const Wv* w = &s->m_36->v[i]',w)))

G('00a9466c','int id, int i, Wi* o','iiP2Wi',O,'int',w=1200)
