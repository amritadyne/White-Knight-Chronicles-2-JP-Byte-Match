exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import itertools
s=rd(0x231ae0); print(s[s.index('int fn_00231ae0'):][:600])
i=s.index('M_* m = M;'); j=s.index('fn_00275a20(r)',i)
T={}
F='0x10000000'
ob={'a':'Obj* o = *g.p; Rec* r = (Rec*)((u32)o + o->o1) + W->i;','b':'Rec* r = (Rec*)((*g.p)->o1 + (u32)*g.p) + W->i;','c':'Rec* r = (Rec*)((u32)*g.p + (*g.p)->o1) + W->i;'}
for (k,o),w1,w2,w3,od in itertools.product(ob.items(),'mM','mM','mM',range(3)):
    f=f'{w1}->f |= {F};'; g=f'Ref& g = {w2}->h;'; m='M_* m = M;'
    T[k+w1+w2+w3+str(od)]=s[:i]+' '.join([(m,f,g),(m,g,f),(g,m,f)][od])+' '+o.replace('W',w3)+' '+s[j:]
    if w1+w2+w3=='MMM': T[k+'no'+str(od)]=(s[:i]+' '.join([(f,g),(g,f),(g,f)][od])+' '+o.replace('W',w3)+' '+s[j:]).replace('m->j','M->j')
fam.sv(0x231ae0,T,4)
