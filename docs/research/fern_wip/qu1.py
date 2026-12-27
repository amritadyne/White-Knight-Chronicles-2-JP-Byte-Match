import re,sys
from rj import *
s=re.sub(r'\n// as.*','',open(S+'/keep/b30cc.cpp').read()); s=re.sub(r'^#include.*\n','',s,flags=re.M)
b=s.rindex('Op* f(T* t'); H=s[:b]; print(re.findall(r'.*(?:struct Op|struct Bf|struct At|Op\* fail|Nm& sn|void sn)[^\n]*',H))
H+='struct Op_tw : Op {}; struct Bf_tw : Bf {};\nstatic inline bool bx_(At* at) { return at && (at->fl & ~0x880) != 0; }\nstatic inline bool by_(At* at) { return at ? (at->fl & ~0x880) != 0 : false; }\nstatic inline bool bz_(At* at) { bool r = false; if (at) r = (at->fl & ~0x880) != 0; return r; }\n'
F='return fail(t, @f, 0x80010707);'
from itertools import permutations
st=['@a->ty = 16;','@a->st = 1;','@a->a168 = 272;','@a->a144 = b;']
B='''Op* f(T* t, At* at, Bf* b, u32 x) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; Op_tw* o2 = (Op_tw*)o; @A if (@Z) F @C if (@D) F @E return fn_00ad2178(t, @f); }'''.replace('F',F)
E=['sn(&@b->nm, b->s);','@c->a112 = b->a;','@c->a128 = b->b;','@c->w84 = x;','@c->w80 = bad;']
o=dict(A=[' '.join(p) for p in permutations(st)],Z=['unlikely(b == 0)','unlikely(unlikely(b == 0))','unlikely(!b)','unlikely(b2 == 0)'],
 C=['%s bad = %s;'%(t,x) for t in ('bool','u8','int','u32') for x in ('false; if (at) bad = (at->fl & ~0x880) != 0','bx_(at)','by_(at)','bz_(at)','at && (at->fl & ~0x880) != 0','at ? (at->fl & ~0x880) != 0 : false','unlikely(at != 0) && (at->fl & ~0x880) != 0','at != 0 && unlikely((at->fl & ~0x880) != 0)','false; if (unlikely(at != 0)) bad = (at->fl & ~0x880) != 0','false; if (at && (at->fl & ~0x880)) bad = true','at && bool(at->fl & ~0x880)')],
 D=['unlikely(bad)','bad','unlikely(bad != 0)','unlikely((bool)bad)'],E=[' '.join(p) for p in permutations(E)],a=['o','o2'],b=['o','o2'],c=['o','o2'],f=['o','o2'])
o['T']=['b','b2']
B=B.replace('Op_tw* o2 = (Op_tw*)o;','Op_tw* o2 = (Op_tw*)o; Bf_tw* b2 = (Bf_tw*)b;')
def g(c):
    x=B
    for k in 'AZCDEabcf': x=x.replace('@'+k,c[k])
    x=x.replace('b->s','b2->s' if c['T']=='b2' else 'b->s').replace('b22','b2'); return H+x
if __name__=='__main__': rand('00ad30cc',o,g,float(sys.argv[1]),list(o),seed=int(sys.argv[2]))
