import la1; from la1 import *
F.clear()
for w in W5:
  for a in 'ac':
   for ba in BA:
    for bo in 'ab':
     t=mk(w,'a','m',a,ba,bo,'a')
     A_('00b172ac',w+a+ba+bo,t.replace(' Ob() {',' __attribute__((always_inline)) Ob() {'))
     if w=='a': A_('00b172ac',w+a+ba+bo+'n',re.sub(r' Ob\(\) \{([^}]*)\}','',t))
if __name__=='__main__': main()
