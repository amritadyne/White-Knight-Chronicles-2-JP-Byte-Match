from bv import *
s=g('00dd5068')
b=R(s,('u32 i, const struct Q& s,','u32 i, Q s,'),('void SM::w(const struct Q& s, int k)','void SM::w(Q s, int k)'),('_ZN2SM1wERK1Qi','_ZN2SM1wE1Qi'))
c=b; b=b.replace('void w(const struct Q& s, int k);','void w(Q s, int k);')
V=[R(b,('struct Q;','typedef u64 Q;'),('SM1wE1Qi','SM1wEyi')),R(b,('struct Q;','struct Q { const void* p; Q(const void* a) : p(a) {} };')),R(b,('struct Q;','struct Q { u32 a; };'),('const u32 q = k != 5;','const u32 q = k != 5; Q t = s;'),('fn_00da39f8(i, s','fn_00da39f8(i, t')),
R(b,('struct Q;','struct Q { u32 a; };'),('{ m_64 = k; const u32 q = k != 5; for','{ m_64 = k; const u32 q = k != 5; hkArray<Tr>& A = m_36; for'),('m_36.getSize()','A.getSize()'),('&m_36[i]','&A[i]')),
R(c,('struct Q;','struct Q { u32 a; };'),('{ m_64 = k; const u32 q = k != 5; for (int i = 0; i < m_36.getSize(); i++) fn_00da39f8(i, s, (u32)q, &m_36[i].m_12); m_20 = 1; }','{ g(s, k); } '),('void w(const struct Q& s, int k);','void g(Q s, int k) { m_64 = k; const u32 q = k != 5; for (int i = 0; i < m_36.getSize(); i++) fn_00da39f8(i, s, (u32)q, &m_36[i].m_12); m_20 = 1; } void w(Q s, int k);')) ]
go('00dd5068',V)
B0='void SM::w(Q s, int k) { m_64 = k; const u32 q = k != 5; for (int i = 0; i < m_36.getSize(); i++) fn_00da39f8(i, s, (u32)q, &m_36[i].m_12); m_20 = 1; }'
b=b.replace('struct Q;','struct Q { u32 a; };')
C=['typedef struct { u32 a, b; } Q;','typedef u64 Q;','struct Q { const void* p; };','struct Q { const void* p; Q(){} Q(const Q& o) : p(o.p) {} };','typedef struct { u64 b; } Q;','struct Q { u32 a[1]; };','struct Q { u16 a, b; };']
V=[]
for c in C:
    x=b.replace('struct Q { u32 a; };',c)
    if 'u64 Q' in c: x=x.replace('SM1wE1Qi','SM1wEyi')
    if '} Q;' in c: pass
    V+= [x, x.replace('(u32)q, ','(u32)(k != 5), ').replace('const u32 q = k != 5; ',''), x.replace('m_20 = 1; }','this->m_20 = 1; }').replace('void SM::w(Q s, int k) { ','void SM::w(Q s, int k) { SM* const me = this; ').replace('m_36.getSize()','me->m_36.getSize()').replace('&m_36[i]','&me->m_36[i]'),x.replace('m_64 = k; const u32 q = k != 5;','const u32 q = k != 5; m_64 = k;'),x.replace('fn_00da39f8(i, s,','const Q t = s; fn_00da39f8(i, t,').replace('i++) const Q t = s; fn_00da39f8(i, t, (u32)q, &m_36[i].m_12);','i++) { const Q t = s; fn_00da39f8(i, t, (u32)q, &m_36[i].m_12); }')]
r,D=bat.score('00dd5068',V,n=1,fl=FL); print(r); print(bat.comp.err[:300] if 999 in r else '')
