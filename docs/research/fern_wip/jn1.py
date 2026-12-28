from hv1 import *; from cds import *; import gmk
s=open(S+'/best/00e70b50.cpp').read(); s=s if 'wkc2.h' in s else '#include "wkc2.h"\n'+s; init('00e70b50',s)
i=s.index('struct A2 { u32* d;'); 
T='''struct A2 { u32* d; int n; int c; A2() { d = 0; n = 0; c = 0x80000000; } A2(int k) { d = 0; n = 0; c = 0x80000000; rr(k, 4); } void rr(int n, int s) __asm__("fn_00c86700"); void rs(int k) { const int o = c & 0x3fffffff; if (o < k) { int c2 = 2; c2 *= o; rr(k < c2 ? c2 : k, 4); } } };
struct A3 { void** d; int n; int c; A3() { d = 0; n = 0; c = 0x80000000; } }; struct A4 { void** d; int n; int c; A4(int k) { d = 0; n = 0; c = 0x80000000; rr(k, 4); } void rr(int n, int s) __asm__("fn_00c86700"); };
struct T4 { u32 a, b, c, d; void z() { a = 0; b = 0; d = c = 0; } }; struct AS { u32 a; u16 b; AS() { a = -47; b = 0; } };
struct HB { u16 a, b, c; A4 m_8; HB() : m_8(4) { a = 0; c = b = 512; } };
struct CO : hkReferencedObject { T4 m_8; Wo* m_24; u32 m_28; CO(Wo* w) { m_24 = w; } };
struct SI : CO { u16 m_32; u16 m_34; u32 hi : 8, b22 : 2, b20 : 2, b18 : 2, b16 : 2, b14 : 2, b12 : 2, b10 : 2, lo : 10; AS m_40; float m_48, m_52; A3 m_56; float m_68; A2 m_72; HB m_84; SI(Wo* w); };
SI::SI(Wo* w) : CO(w), m_34(0xffff), b22(0), b18(0), b14(1), b12(1), b10(0), m_48(0.0f), m_52(0.0f), m_68(-10.0f) { b16 = 0; m_8.z(); b20 = m_28 = 0; m_72.rs(4); }
// as ._ZN2SIC1EP2Wo 00e70b50
'''
t=s[:i]+T
B0='b16 = 0; m_8.z(); b20 = m_28 = 0; m_72.rs(4);'
r=cds('00e70b50',t,[('co','struct CO : hkReferencedObject { T4 m_8; Wo* m_24; u32 m_28; CO(Wo* w) { m_24 = w; } };',['struct CO : hkReferencedObject { T4 m_8; Wo* m_24; u32 m_28; CO(Wo* w) : m_24(w) {} };']),
 ('z','a = 0; b = 0; d = c = 0;',['a = 0; b = 0; c = 0; d = 0;','d = 0; a = 0; b = 0; c = 0;','a = b = c = d = 0;']),
 ('bd',B0,['b16 = 0; m_8.z(); m_28 = 0; b20 = 0; m_72.rs(4);','m_8.z(); b16 = 0; b20 = m_28 = 0; m_72.rs(4);','m_8.z(); m_28 = 0; b16 = 0; b20 = 0; m_72.rs(4);']),
 ('hb','a = 0; c = b = 512;',['a = 0; b = 512; c = 512;','c = b = 512; a = 0;','b = 512; c = 512; a = 0;','a = 0; c = 512; b = 512;']),
 ('as','AS() { a = -47; b = 0; }',['AS() : a(-47), b(0) {}','AS() { b = 0; a = -47; }']),
 ('fl','m_48(0.0f), m_52(0.0f)',['m_48(0.0f), m_52(0)','m_48(0), m_52(0)'])],secs=60,out='hp/jn1'); raw(r,n=0,m=70)
