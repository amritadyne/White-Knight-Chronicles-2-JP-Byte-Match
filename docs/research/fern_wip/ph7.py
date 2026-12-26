import ph6
from ph6 import *
F.clear(); random.seed(5)
for a in ('00acb738','00acb620'):
  L=[]
  for i in range(260):
    ai=p(AI) if i%2 else AI
    if ai.index('b = v;')<ai.index('v = (E*)inl;'): ai=[{'b = v;':'b = (E*)inl;','v = (E*)inl;':'v = b;'}.get(x,x) for x in ai]
    ri=[x for x in (p(RI) if i%4>1 else RI) if 'hd =' not in x and 'ini' not in x]
    how=random.randrange(4)
    k=random.randrange(len(ri)+1)
    ri[k:k]=[['hd = &b0;','hd->ini(inl, 4);'],['hd = (B*)(u32)&b0;','hd->ini(inl, 4);'],['B* b = (B*)(u32)&b0; hd = b;','b->ini(inl, 4);'],['B* b = in(&b0); hd = b;','b->ini(inl, 4);']][how]
    x=gen(a,p(BI) if i%3 else BI,ai,ri,'u32','vt = (u32)lbl_01366018;',i%5>0).replace('R(Al* a, u32 t)','static B* in(void* p) { return (B*)p; } R(Al* a, u32 t)')
    if i%7>3: x=x.replace('q(sg.al','q(r.al')
    if i%11>6: x=x.replace('{ f1 = 0; f2 = 0; }','{ f2 = 0; f1 = 0; }')
    L.append(x)
  add(a,L)
if __name__=='__main__': run(1500)
