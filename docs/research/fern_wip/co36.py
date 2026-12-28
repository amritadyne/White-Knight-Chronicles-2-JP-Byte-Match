from co35 import *
ER=HP[HP.index('Bs& erase(u32 off = 0'):]; ER=ER[:ER.index('return *this;\n  }')+len('return *this;\n  }')]
XF={'0':ER,'i':ER.replace('Bs& erase(u32 off = 0','Bs& erase(int off = 0').replace('m_n < off','m_n < (u32)off')}
XF['j']=XF['i'].replace('my() + off','my() + (u32)off'); XF['k']=ER+'\n  '+ER.replace('Bs& erase(u32 off = 0, u32 n = (u32)-1) {','Bs& erasei(int o_) { u32 off = o_, n = (u32)-1;'); XF['l']=XF['i'].replace('m_n - off','m_n - (u32)off')
if __name__=='__main__':
  J=[]
  for x in XF:
    for a,q,t in (('1','a','uiii'),('1','b','uiii'),('q','a','uiii'),('q','b','uiii'),('u','a','uiii'),('c1','b','iuuu'),('2','a','uiii'),('5','a','uiii')):
     for i in '0r':
      for e in (0,1):
        for r in 'JI':
          for lo in 'gb':
            s=m24(a,q,i,e,t,'g',r=r).replace(ER,XF[x]); 
            if x=='k': s=s.replace('erase(n); else','erasei(n); else')
            if lo=='b': s=s.replace(LPS['g'].split('@@')[0],LPS['r'].split('@@')[0]).replace('break;','break;') if 0 else s
            J.append((s,x+a+q+t+i+str(e)+r))
  J=list({s:(s,k) for s,k in J}.values()); print(len(J)); runj2(J,top=22)
