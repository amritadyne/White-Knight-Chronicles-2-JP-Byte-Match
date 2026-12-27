from lv import *
cs=lambda p:o.read(p,64).split(b'\0')[0].decode()
a=0xc94d4c; ev=events(a); st={k:v or ('b',1) for k,v in ev[0][2].items()}; n=max(st)//12+1
rows=[(st[12*i][1],cs(st[12*i+4][1]),st[12*i+8][1],st[12*i+10][1]) for i in range(n)]
print(n,rows[:3],rows[-2:],sum((12*i+k) in st for i in range(n) for k in (0,4,8,10)))
E='template <class T, class S> struct hkEnum { S m_storage; %s hkEnum(T t) : m_storage(%s) {} };'
T={}
en='enum hkType { TYPE_VOID, TYPE_MAX = 34 }; '
def agg(f): return ', '.join('{%s}'%f(r) for r in rows)
B='#include "wkc2.h"\n'+en+'\n'
for c,x in (('d','hkEnum() {}'),('n','')):
  for cast in ('(S)t','t'):
    e=E%(x,cast)
    T['00c94d4c',c,cast,'agg']=B+e+'\nstruct TP { hkEnum<hkType, u8> m_type; const char* m_name; s16 m_size, m_align; };\nstatic const TP g_tp[] = {%s};\nconst TP* tpx() { return g_tp; }\n'%agg(lambda r:'(hkType)%d, "%s", %d, %d'%r)
    T['00c94d4c',c,cast,'ctor']=B+e+'\nstruct TP { hkEnum<hkType, u8> m_type; const char* m_name; s16 m_size, m_align; TP(hkType t, const char* n, int s, int l) : m_type(t), m_name(n), m_size(s), m_align(l) {} };\nstatic const TP g_tp[] = {%s};\nconst TP* tpx() { return g_tp; }\n'%', '.join('TP((hkType)%d, "%s", %d, %d)'%r for r in rows)
    T['00c94d4c',c,cast,'glob']=T['00c94d4c',c,cast,'agg'].replace('static const TP g_tp[]','extern const TP g_tp[];\nconst TP g_tp[]')
import pickle; pickle.dump(T,open('/tmp/claude-0/s/551377546439/scratchpad/lv9.pk','wb'))
for f in ('-O2 -fno-strict-aliasing -fno-exceptions -fno-section-anchors','-O3 -fno-strict-aliasing -fno-exceptions','-O2 -fno-strict-aliasing -fno-exceptions'):
    print(f)
    for x in score(T,f)[:4]: print(x)
