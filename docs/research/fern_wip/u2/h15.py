import sys; sys.argv=['x','1']
import f15; from f15 import *
T=bat.target('001c15a0'); ko=[ast.literal_eval(l) for l in open(S+'/b5_001c15a0.txt')][:4]
IT.update({'x1':'cache* c = &t->c; u32 n = t->count; c->init(12, n, 0, true);','x2':'t->c.init(12, t->count, resource_ref(0), true);','x3':'t->c.init(12, (int)t->count, 0, true);','x4':'t->c.setup5(12, t->count, 0);','x5':'t->c.setup6(12, t->count, 0);','x6':'t->c.setup7(t->count);','x7':'t->c.setup8(t->n());','x8':'t->c.init(12, t->n(), 0, true);','x9':'t->c.setup9(t->count);','y1':'t->reserve(t->count);','y2':'t->reserve(t->n());'})
EX='''    int setup5(int id, u16 n, resource_ref v) { return init(id, n, v, true); }
    int setup6(int id, const u16& n, resource_ref v) { return init(id, n, v, true); }
    int setup7(const u16& n) { return init(12, n, 0, true); }
    int setup8(u32 n) { group = 12; none = 0; grows = true; return resize(n); }
    int setup9(u16 n) { return init(12, n, 0, true); }
'''
J=[(k[:15]+(i,)+k[16:]) for k in ko for i in IT]
J=list(dict.fromkeys(J))
def mks(k):
    s=f15q(k); 
    return s and s.replace('    int setup(int id',EX+'    int setup(int id',1).replace('bool kind; };','bool kind; u32 n() const { return count; } int reserve(u32 n) { return c.init(12, n, 0, true); } };')
def g(k):
    s=mks(k); r=compf('001c15a0',J.index(k),s,['-O2']) if s else 'x'; return (9999,0,k) if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),k[14:],'r31,r0' in ' '.join(r[1][24:34]),s)
Z=[]
for z in Z[:16]: print(z[:4])

print('T',T[22:40])
for so in SO:
    k=ko[0]; k=k[:12]+(so,)+k[13:]; s=mks(k); r=compf('001c15a0',900,s,['-O2']); print(so,bat.sc(T,r[1]),r[1][22:40])
