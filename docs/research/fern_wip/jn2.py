from hv1 import *; from oclimb import *; import gmk
s=open(S+'/hp/jn1.cpp').read(); init('00e70b50',s)
o='struct CO : hkReferencedObject { T4 m_8; Wo* m_24; u32 m_28; CO(Wo* w) { m_24 = w; } };'; assert o in s
s=s.replace(o,'struct CO : hkReferencedObject { T4 m_8; };').replace('struct SI : CO { u16 m_32;','struct SI : CO { Wo* m_24; u32 m_28; u16 m_32;')
i=s.index('SI::SI(Wo* w) :'); e=s.index('}',i)+1
V={'a':(': m_24(w), m_34(0xffff), b22(0), b18(0), b14(1), b12(1), b10(0), m_48(0.0f), m_52(0.0f), m_68(-10.0f) {',['b16 = 0;','m_8.z();','m_28 = 0;','b20 = 0;','m_72.rs(4);']),
'b':(': m_48(0.0f), m_52(0.0f), m_68(-10.0f) {',['m_24 = w;','m_34 = 0xffff;','b22 = 0;','b18 = 0;','b14 = 1;','b12 = 1;','b10 = 0;','b16 = 0;','m_8.z();','m_28 = 0;','b20 = 0;','m_72.rs(4);']),
'c':(': m_24(w), m_34(0xffff), b22(0), b18(0), b14(1), b12(1), b10(0), m_48(0.0f), m_52(0.0f), m_68(-10.0f) {',['b16 = 0;','m_8.a = 0;','m_8.b = 0;','m_8.c = 0;','m_8.d = 0;','m_28 = 0;','b20 = 0;','m_72.rs(4);'])}
for k in sys.argv[1]:
  il,st=V[k]; print(k); r=climb(lambda q:s[:i]+'SI::SI(Wo* w) '+il+' '+' '.join(q)+' }'+s[e:],st,45,1,'hp/jn2_'+k); raw(r,n=0,m=50)
