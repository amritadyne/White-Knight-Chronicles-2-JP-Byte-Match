import sys; sys.argv=['x','1']
import fg; from fg import *
CUR[0]='00c07110'; k=('A', '-', '-', 'A', ('y', 'g', '-'), 'd', 'a', '-', 'rq', 'ref', 'v', '-', 'gnr', '-', 'r', '1')
for m in MXN:
    s=grow_src(k+(m,)); r=compf('00bd4e7c',5,s,['-O2']) if s else 'none'; print(m, s and len(s), r if isinstance(r,str) else (len(r[1]),bat.sc(bat.target(CUR[0]),r[1])))
    if r=='x' and m=='a': print(famlib.ERR[-1][:600])
s=grow_src(k+('a',)); i=s.index('u32 m = used'); print(s[i-400:i+300])
