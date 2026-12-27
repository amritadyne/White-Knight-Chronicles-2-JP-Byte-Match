from rf1 import *
s0=open(S+'/u2/rj4.py').read()
s0=s0[:s0.index('s0=s0.replace("try2')]+'exec(s0[:s0.rindex("try2(")])\n'
exec(s0)
W=[]
for v in V:
    for t in ('u32 n = 0, t = 0;','u32 t = 0, n = 0;'):
        x=v.replace('u32 n = 0, t = 0;',t); W.append(x)
        W.append(x.replace('Bk* m_36; Bk* m_40;','Bk* volatile m_36; Bk* m_40;'))
try2('00b31d7c',W,1300)
