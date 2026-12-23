import z6; from z6 import *
F.clear()
CS2=[4,5,6,7,8,9,10,11,12]
def share(t,cs,nm,where):
  for c in cs:
    m=re.search(r'case %d: \{ int v; (.*?) break; \}'%c,t); assert m,c
    t=t.replace(m.group(0),'case %d: { '%c+re.sub(r'\bv\b',nm,m.group(1))+' break; }')
  return t.replace(where,where+' int %s;'%nm,1)
for i in (3,2):
  t=o5['0%d'%i]
  for n in range(2,9): A_('00b5f340','%dA%d'%(i,n),share(t,CS2[:n],'w',D3[i]))
  for n in range(2,8): A_('00b5f340','%dB%d'%(i,n),share(t,CS2[-n:],'w',D3[i]))
  A_('00b5f340','%dC'%i,share(t,[5,6,10,12],'w',D3[i]))
  A_('00b5f340','%dD'%i,share(share(t,[5,6,10,12],'w',D3[i]),[4,7,8,9,11],'z',D3[i]))
  A_('00b5f340','%dE'%i,share(t,[4,7,8,9,11],'z',D3[i]))
if __name__=='__main__': main()
