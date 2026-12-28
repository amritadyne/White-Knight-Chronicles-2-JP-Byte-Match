import sys
from so import *
w=sys.argv[1]
if w=='1':
  t=open('/tmp/claude-0/s/551377546439/scratchpad/best/00e364e0.cpp').read()
  body=t[t.index('struct MSt'):t.index('// as ')]
  body=body.replace('extern "C" void sv_(void* s, void* a, void* b, void* c) __asm__("._01056d54");','extern "C" void sv_(<P0> s, <P1> a, <P2> b, <P3> c) __asm__("._01056d54");')
  i=body.index('static inline void svw('); j=body.index('int f(void** x')
  body=body[:i]+'''static inline void svw(void* t, void* a, void* b, void* c) { sv_((<P0>)t, (<P1>)a, (<P2>)b, (<P3>)c); } static inline void svw3(void* c, void* b, void* a, void* t) { sv_((<P0>)t, (<P1>)a, (<P2>)b, (<P3>)c); } struct So { void go(void* a, void* b, void* c) { sv_((<P0>)((char*)this + 512), (<P1>)a, (<P2>)b, (<P3>)c); } };
'''+body[j:]
  i=body.index('  tl("LtInt'); j=body.index('Ts* const s = j.m_16;')
  body=body[:i]+'''<TT> tl("LtIntegrate", "StSolve"); <J1> { <VV> <Z1> <MS> <CL> } <J9> '''+body[j:]
  body=body.replace('{ const u16 a = j.m_8; const int b = j.m_12; Ts* const c = j.m_16; const int d = j.m_20; h.m_12 = b; h.m_8 = a; h.m_16 = c; h.m_20 = d; }','<HC>')
  if '<HC>' not in body: print('no HC'); 
  body=body.replace('(W*)k','k')
  A='char* const a0 = j.m_24;'
  solve('00e364e0','_Z1fPPvS_R2JB',body,P0=['void*','u32','const void*'],P1=['void*','u32'],P2=['void*','u32'],P3=['void*','u32'],
   TT=[''],J1=['Jb& j = (Jb&)j_; const Jb* q2 = (const Jb*)&j_;','const Jb* q2 = (const Jb*)&j_; Jb& j = (Jb&)j_;'],J9=['','q2 = (const Jb*)&j_;'],
   VV=[A+' char* const b = a0 + j.m_32; char* const a = a0 + j.m_36; char* const c = a0 + j.m_40;',A+' char* const a = a0 + j.m_36; char* const b = a0 + j.m_32; char* const c = a0 + j.m_40;',A+' char* const c = a0 + j.m_40; char* const b = a0 + j.m_32; char* const a = a0 + j.m_36;',A+' char* const c = a0 + j.m_40; char* const a = a0 + j.m_36; char* const b = a0 + j.m_32;'],
   Z1=['W zz; zz.zero();','const V4 z_ = ZERO(); W zz; zz.q = z_;','W zz = {ZERO()};'],
   MS=['ms(c, &zz, (u32)(j.m_48 * 4 + 15) >> 4);','const int n = (u32)(j.m_48 * 4 + 15) >> 4; ms(c, &zz, n);','ms(c, &zz, (int)((u32)((int)(j.m_48 * sizeof(float)) + 15) >> 4));'],
   CL=['sv_((<P0>)((char*)*x + 512), (<P1>)a, (<P2>)b, (<P3>)c);','svw((char*)*x + 512, a, b, c);','svw3(c, b, a, (char*)*x + 512);','((So*)*x)->go(a, b, c);','char* const t = (char*)*x + 512; svw(t, a, b, c);'],
   HC=['{ const u16 a = j.m_8; const int b = j.m_12; Ts* const c = j.m_16; const int d = j.m_20; h.m_12 = b; h.m_8 = a; h.m_16 = c; h.m_20 = d; }','{ const int b = j.m_12; const u16 a = j.m_8; Ts* const c = j.m_16; const int d = j.m_20; h.m_12 = b; h.m_16 = c; h.m_8 = a; h.m_20 = d; }','h = *(const Hd*)&j.m_8;','{ const Hd t = *(const Hd*)&j.m_8; h = t; }','{ const u16 a = j.m_8; const int b = j.m_12; Ts* const c = j.m_16; const int d = j.m_20; h.m_12 = b; h.m_16 = c; h.m_8 = a; h.m_20 = d; }','{ const int b = j.m_12; Ts* const c = j.m_16; const u16 a = j.m_8; const int d = j.m_20; h.m_12 = b; h.m_16 = c; h.m_8 = a; h.m_20 = d; }','{ const u16 a = j.m_8; const int b = j.m_12; Ts* const c = j.m_16; const int d = j.m_20; h.m_8 = a; h.m_12 = b; h.m_16 = c; h.m_20 = d; }'])
