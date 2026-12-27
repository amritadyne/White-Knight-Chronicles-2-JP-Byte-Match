exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
A=stub('int','stub_00a97dfc','void*, u8*, int'); B=stub('void','stub_00a988d8','void*, Cm*'); B2='extern "C" void fn_00a988d8(void*, Cm*);\n'
C='struct Cm { int m_0, m_4, m_8; int z[5]; };\n'
IN=['m.m_0 = K; m.m_4 = c; m.m_8 = V;','m.m_4 = c; m.m_0 = K; m.m_8 = V;','m.m_8 = V; m.m_4 = c; m.m_0 = K;','m.m_0 = K; m.m_8 = V; m.m_4 = c;']
for cs in ('stub','fn'):
 for i in IN:
  for w in (0,1,2,3,4,5):
   i1=i.replace('K','2').replace('V','1'); i2=i.replace('K','4').replace('V','v')
   call=cs+'_00a988d8(s, &m);'
   b={0:'int c = stub_00a97dfc(s, p, k); if (v) { Cm m; %s %s } else { Cm m; %s %s }'%(i1,call,i2,call),
      1:'int c = stub_00a97dfc(s, p, k); if (v == 0) { Cm m; %s %s return; } Cm m; %s %s'%(i2,call,i1,call),
      2:'Cm m; if (v) { %s %s } else { %s %s }'%(i1,call,i2,call),
      3:'int c = stub_00a97dfc(s, p, k); if (v) on(s, c); else of(s, c, v);',
      4:'int c = stub_00a97dfc(s, p, k); if (v) sn(s, 2, c, 1); else sn(s, 4, c, 0);',
      5:'int c = stub_00a97dfc(s, p, k); if (v) sn(s, 2, c, 1); else sn(s, 4, c, v);'}[w]
   if w==2: b='int c = stub_00a97dfc(s, p, k); '+b
   h=C+A+(B if cs=='stub' else B2)+'static inline void on(void* s, int c) { Cm m; %s %s } static inline void of(void* s, int c, int v) { Cm m; %s %s } static inline void sn(void* s, int k_, int c, int v) { Cm m; %s %s }\n'%(i1,call,i2,call,i.replace('K','k_').replace('V','v'),call)
   for rt in ('int','u32'):
    for sg in (0,1):
     O.append((h.replace('int stub_00a97dfc',rt+' stub_00a97dfc').replace('static int __','static %s __'%rt),b if not sg else b.replace('(s, ','((void*)s, ')))
G('00a98998','void* s, u8* p, int k, int v','PvPhii',O,w=900)
G('00a98998','void* s, u8* p, int k, bool v','PvPhib',O,w=900)
