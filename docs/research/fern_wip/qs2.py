import re,os
os.environ['X']='1'
src=open(os.environ['S']+'/qs1.py').read().rsplit("desc('00ac9870'",1)[0]; exec(src)
from rj import rand
H=H.replace('struct I { u32 z[9]; S* s; u64 y[3]; };','@J')
H=H.replace('struct T { ','struct T; struct T { ',1)
o['J']=['struct I { u32 z[9]; S* s; u64 y[3]; };','struct I { s64 q[4]; u32 z; S* s; u64 y[3]; };','struct I { s64 q[4]; u32 z; S* s; u64 y[3]; I() { __builtin_memset(this, 0, sizeof(*this)); } };','struct I { u32 z[9]; S* s; u32 y[6]; } __attribute__((aligned(16)));','struct I { u32 z[2]; void* t; u32 z1[6]; S* s; u32 y[5]; void* cb; } __attribute__((aligned(16)));','struct I { u8 b[36]; S* s; u8 y[24]; } __attribute__((aligned(16)));','struct I { s64 q[4]; bool on; S* s; u32 y[6]; };']
o['Q']=['I i = {0};','I i; memset(&i, 0, sizeof(i));','I i = {};','I i = I();']
o['Q'][1]='I i; __builtin_memset(&i, 0, sizeof(i));'
o['T']=['t->v5(&i);','t2->v5(&i);','(t->*&T::v5)(&i);','T& r = *t; r.v5(&i);','I* p = &i; t->v5(p);']
o['W']=['S s = {0};','S s = {}; ','S s; __builtin_memset(&s, 0, sizeof(s));']
o['A']=['T* t2 = t;','struct T3; T_tw* t2 = (T_tw*)t;']
H=H.replace('static inline Nm& sn','struct T_tw : T {};\nstatic inline Nm& sn')
def g(c):
    x=H.replace('@J',c['J'])+'void f(T* t) { fn_00c5eb48(t); %s %s %s }'%(c['A'],c['W'],c['B'])
    x=re.sub(r'@V',c['V'],x).replace('I i = {0};',c['Q'])
    if '()' in c['J'][30:] and '=' in c['Q']: x=x.replace(c['Q'],'I i;')
    return x.replace('t->v5(&i);',c['T']) if True else x
rand('00ac9870',o,g,95,['J','Q','T','W','A','B','V'])
