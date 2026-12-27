exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
import itertools
t=open(S+'/u2/xi.py').read(); exec(t[t.index("H=SY+DL"):t.index("JQ='union")].replace('fn_00bcdd50(void*, void*);','fn_00bcdd50(void*, void*);').replace('u32 a, u32 b) { return sy2(190, a, b)','u32 a, int b) { return sy2(190, a, (u32)b)').replace('int fn_00bcdd50','s64 fn_00bcdd50')) 
O=[]
for y in ('int y[4];','int y[5];','int y[8];'):
 h='struct Cm { int a, b, c; %s }; struct Sq; '%y+stub('int','stub_00a97dfc','Sq*, int, int')+stub('void','stub_00a988d8','Sq*, Cm*')
 for a in ('c.a = 2; c.b = v; c.c = 1;','c.b = v; c.a = 2; c.c = 1;'):
  b2=a.replace('= 2','= 4').replace('= 1','= n')
  hh=h+'static inline void s2(Sq* q, int v) { Cm c; %s stub_00a988d8(q, &c); }\nstatic inline void s4(Sq* q, int v, int n) { Cm c; %s stub_00a988d8(q, &c); }\n'%(a,b2)
  for b in ('int v = stub_00a97dfc(q, a, b); if (n) s2(q, v); else s4(q, v, n);','int v = stub_00a97dfc(q, a, b); if (n == 0) s4(q, v, n); else s2(q, v);','int v = stub_00a97dfc(q, a, b); if (n) { s2(q, v); return; } s4(q, v, 0);'): O.append((hh,b))
G('00a98998','Sq* q, int a, int b, int n','P2Sqiii',O)
# SetFilterMode
H=DL+'struct Sn { char z[60]; char m_60[508]; s8 m_568[4]; }; extern "C" Sn* fn_00a9c84c(int, const char*);\n'+stub('void','stub_00aa6dcc','void*, int')
H=H.replace('extern "C" Sn* fn_00a9c84c(int, const char*);','')+stub('Sn*','stub_00a9c84c','int, const char*')
O=[]
for x in ('extern "C" Sn* fn_00a9c84c(int, const char*);\n',):
 for ty in ('s8','u8'):
  h=DL+'struct Sn { char z[60]; char m_60[508]; %s m_568[4]; }; '%ty+x+stub('void','stub_00aa6dcc','void*, int')
  e1=EE('sgxsnd.c',1996,'out of filter index (%d)','i'); e2=EE('sgxsnd.c',2039,'unknown fileter mode (%d)\\n','m')
  for bd in ('Sn* s = fn_00a9c84c(id, "SetFilterMode"); if (!s) return; if ((u32)i > 3) { %s return; } if ((u32)m > 4) { %s return; } s->m_568[i] = m; stub_00aa6dcc(s->m_60, i + 26);'%(e1,e2),'Sn* s = fn_00a9c84c(id, "SetFilterMode"); if (!s) return; if (i < 0 || i > 3) { %s return; } switch (m) { case 0: case 1: case 2: case 3: case 4: s->m_568[i] = m; stub_00aa6dcc(s->m_60, i + 26); break; default: %s }'%(e1,e2)):
   O.append((h,bd)); O.append((h,bd.replace('Sn* s = fn','u32 mm = m; Sn* s = fn').replace('(u32)m','mm')))
G('00a9f080','int id, int i, int m','iii',O)
# sequence step
SQ='struct Sq { char z[56]; int (*m_56)(Sq*); char y[16]; int m_76; char x[5]; u8 m_85; }; '
H=DL+SQ+stub('int','stub_00a9a2cc','void*, Sq*, int'); e=EE('sgxseq.c',2072,'infinity loop !!!\\n')
G('00a9b57c','void* p, Sq* s, int n','PvP2Sqi',[
 'if (!s->m_85) { int i = 0; while (s->m_76 <= 0) { if (s->m_56(s) > 0) break; if (i > 16384) { %s s->m_85 = 1; return; } int r = stub_00a9a2cc(p, s, 1); i++; if (r == 0) return; if (s->m_85) break; } if (i > 16383) { %s s->m_85 = 1; return; } } if (s->m_56(s) > 0) s->m_76 -= n; else s->m_85 = 1;'%(e,e),
 'int i = 0; while (!s->m_85 && s->m_76 <= 0 && s->m_56(s) <= 0) { if (i == 16385) break; i++; if (!stub_00a9a2cc(p, s, 1)) return; } if (i >= 16384) { %s s->m_85 = 1; return; } if (s->m_56(s) > 0) { s->m_76 -= n; return; } s->m_85 = 1;'%e,
 'int i = 0; while (!s->m_85 && s->m_76 <= 0 && s->m_56(s) > 0) { if (i > 16384) break; i++; if (!stub_00a9a2cc(p, s, 1)) return; } if (i < 16384) { if (s->m_56(s) > 0) { s->m_76 -= n; return; } } else { %s } s->m_85 = 1;'%e])
# loop end
SQ='struct Pt { char z[386]; s16 m_386; int m_388; float m_392; }; struct Pa { char z[16]; Pt* m_16; }; struct Ha { int z[3]; int m_12; Pt* m_16; }; struct Sq { char z[16]; Ha* m_16; char y[52]; int m_72, m_76; char x[10]; u8 m_90; char w[17]; int m_108; union { s8 m_112[4]; int m_c[5]; }; }; '
H=DL+SQ+'extern "C" int fn_00a9c9f4(int);\n'; e=EE('sgxseq.c',629,'loop underflow\\n')
A='Pt* t = s->m_16->m_16; if (t->m_386 >= 0) { if (t->m_388 >= fn_00a9c9f4(t->m_386)) return 0; s->m_76 -= (int)(t->m_392 * 1000000.0f); s->m_16->m_12 |= 256; } '
T1='s8 c = s->m_112[s->m_108]; if (c >= 0) { s->m_112[s->m_108] = c - 1; if (c == 0) { s->m_108--; return 1; } } s->m_72 = s->m_c[s->m_108 + 1]; return 1;'
G('00a98f24','Sq* s','P2Sq',['if (s->m_108 < 0) { %s return 1; } if (s->m_90) { s->m_108--; return 1; } '%e+A+T1,'if (s->m_108 < 0) { %s return 1; } if (!s->m_90) { '%e+A+T1.replace('s->m_108--; return 1; } }','goto pop; } }').replace('m_c[s->m_108 + 1]; return 1;','m_c[s->m_108 + 1]; return 1; } pop: s->m_108--; return 1;')],'int',w=500)
