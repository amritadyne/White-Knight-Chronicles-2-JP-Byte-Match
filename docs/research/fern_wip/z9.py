import z6; from z6 import *
F.clear()
for i in range(6):
  t=o5['0%d'%i]; p=D3[i]; n=[c.strip() for c in p[4:-1].split(',')]
  h=t.index('void f(Tt'); t1=t[:h]+t[h:].replace('Su s; s.b = rf','s.b = rf')
  for j in range(4):
    seq=['u16 %s;'%x for x in n]; seq.insert(j,'Su s;'); A_('00b5f340','%dS%d'%(i,j),t1.replace(p,' '.join(seq)))
  A_('00b5f340','%dN'%i,t.replace(p+' while','{ '+p+' while').replace('if (hs) {','} if (hs) {'))
  A_('00b5f340','%dW'%i,t[:h]+t[h:].replace(p,'',1).replace('t->cur->cnt = 0;',p+' t->cur->cnt = 0;',1))
if __name__=='__main__': main()
