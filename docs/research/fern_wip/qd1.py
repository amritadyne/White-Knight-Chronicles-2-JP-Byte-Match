import re
from pk8 import desc
from pw1 import F,add,run,S
import bat
F.clear(); a='00acc2d0'
s=re.sub(r'\n// as.*','',open(S+'/keep/tw_00acc2d0.cpp').read()); i=s.rindex('void f(T'); pre=s[:i]
h=pre+'void f(@A t, Op* o, void* a, void* b, void* c) { @Q if (a) fn_00acb11c(@1, o, a, 0, c); @9 else { @M } }'
tst=['m->ty == 16 && m->a == 0 && m->id == (u32)@4','likely(m->ty == 16) && likely(m->a == 0) && m->id == (u32)@4','unlikely(m->ty == 16) && likely(m->a == 0) && m->id == (u32)@4','unlikely(m->ty == 16) && unlikely(m->a == 0) && m->id == (u32)@4','unlikely(m->ty == 16 && m->a == 0) && m->id == (u32)@4','unlikely(m->ty == 16) && m->a == 0 && m->id == (u32)@4','unlikely(m->ty == 16) && !unlikely(m->a != 0) && m->id == (u32)@4']
M=[]
for t in tst:
  for op in ('if (likely(@3->n != 0)) @3->n->open(@5);','if (@3->n) @3->n->open(@5);','N* n = @3->n; if (likely(n != 0)) n->open(@5);','N* n = @3->n; if (n) n->open(@5);'):
    M+=['Md* m = o->m; if (%s) { m->ow = 0; } else { %s }'%(t,op),'Md* m = o->m; if (%s) { m->ow = 0; return; } %s'%(t,op),'Md* m = o->m; if (%s) { m->ow = m->a; return; } %s'%(t,op)]
Q=['','T_tw* q = (T_tw*)t;','void* q = t;','u32 q = (u32)t;']
o1=dict(A=['T*','T_tw*'],Q=['T_tw* q = (T_tw*)t;','T* q = t;'],M=M); o1['1']=['t','q']; o1['2']=['q','t']; o1['3']=['t','q']; o1['4']=['t','q']
Nn=re.search(r'struct T \{[^}]*?(\w+)\* n;',pre); print(Nn and Nn[0]); o1['M']=[m.replace('N* n',(Nn[1] if Nn else 'N')+'* n') for m in M]
o1['5']=['o','r','(void*)r']; o1['Q']=[q+' Op_tw* r = (Op_tw*)o;' for q in o1['Q']]+o1['Q']; o1['6']=['o','r']; o1['7']=['o','r']; o1['8']=['o','r']; h=h.replace('@1, o','@1, @6').replace('@2, o','@2, @7').replace('void f(@A','struct Op_tw : Op {};\nvoid f(@A'); o1['M']=[m.replace('o->m','@8->m') for m in o1['M']]
o1['9']=['else if (b) fn_00acbf3c(@2, @7, b, 0, c); else if (c) fn_00acbf3c(@2, @7, b, 0, c);','else if (likely(b != 0) || c) fn_00acbf3c(@2, @7, b, 0, c);','else if (b || likely(c != 0)) fn_00acbf3c(@2, @7, b, 0, c);','else if (b || unlikely(c != 0)) fn_00acbf3c(@2, @7, b, 0, c);','else if (b) { al: fn_00acbf3c(@2, @7, b, 0, c); } else if (c) goto al;','else if (b || (u32)c != 0) fn_00acbf3c(@2, @7, b, 0, c);']
def g(c):
    x=h
    for k in '9AQM12345678': x=x.replace('@'+k,c[k])
    return x
if __name__=='__main__': desc(a,o1,g,80)
