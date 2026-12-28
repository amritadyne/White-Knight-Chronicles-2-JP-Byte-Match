import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n601 import *
BB.clear()
O3={'a':'{ int r = getint(@); *st = r | *st; }','b':'{ int r = getint(@); *st = *st | r; }','c':'*st |= (u32)getint(@);','d':'{ int o = *st; *st = o | getint(@); }','e':'*st += 0, *st |= getint(@);','f':'{ int r = getint(@); int o = *st; o |= r; *st = o; }','g':'{ int r = getint(@); int o = *st | r; *st = o; }','h':'st[0] |= getint(@);','i':'{ int& s = *st; s |= getint(@); }'}
ORS.update(O3)
for o in ORS:
  for o3 in ORS:
    for i in '01': BB[o+o3+'1'+i]=bod(o,o3,'1',i)
for o in '02':
  for w in ('u32','int'):
    BB['R'+o+w[0]]='u32 e;' and bod(o,o,'1','0').replace('*st |= 2; else','*st |= 2; else')
J=[(mk(p,g,b),p+g+b) for p in '0' for g in '1' for b in BB]
for b in BB: J.append((mk('0','1',b).replace('int getint(','u32 getint('),'u'+b)); J.append((mk('0','1',b).replace('int* st','u32* st').replace('*st |= 2','*st |= 2'),'U'+b))
if __name__=='__main__': print(run(a,sy,J,['-O2'])[:5])
