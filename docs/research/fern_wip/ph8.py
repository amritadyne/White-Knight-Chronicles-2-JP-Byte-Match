import ph6
from ph6 import *
F.clear(); random.seed(7)
HOW=[['hd = (B*)((u32)this + 20);','hd->ini(inl, 4);'],['u32 m = (u32)this + 20; hd = (B*)m;','((B*)m)->ini(inl, 4);'],['u32 m = (u32)this + 20; B* b = (B*)m; hd = b;','b->ini(inl, 4);'],['u32 m = (u32)&b0; hd = (B*)m;','((B*)m)->ini(inl, 4);'],['hd = &b0;','B* volatile& h = *(B* volatile*)&hd; h->ini(inl, 4);'],['hd = &b0;','B* b = (B*)((u32)this + 20); b->ini(inl, 4);']]
for a in ('00acb738','00acb620'):
  L=[]
  for i in range(300):
    ri=[x for x in (p(RI) if i%4>1 else RI) if 'hd =' not in x and 'ini' not in x]
    k=random.randrange(len(ri)+1); H=HOW[i%6]
    if i%12>5: ri[k:k]=H
    else: ri=[H[0]]+ri+[H[1]]
    x=gen(a,p(BI) if i%5 else BI,AI if i%2 else ['b = (E*)inl;','v = b;','cap = 4;','n = 0;'],ri,'u32','vt = (u32)lbl_01366018;',1)
    if a=='00acb620' and i%7>2: x=x.replace('q(sg.al','q(r.al')
    if i%11>6: x=x.replace('{ f1 = 0; f2 = 0; }','{ f2 = 0; f1 = 0; }')
    L.append(x)
  add(a,L)
if __name__=='__main__': run(1500)
