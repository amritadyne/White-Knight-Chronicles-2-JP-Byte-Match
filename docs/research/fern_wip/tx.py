# tx.py ADDR GLOB [N]: score all variant files for one function
import sys,glob; sys.path.insert(0,'tools'); from beam import *
A=int(sys.argv[1],16); T={f:open(f).read() for f in glob.glob(sys.argv[2])}; r=compile_texts(T,{k:P.flags_at(A) for k in T}); o=Original(); F=load_functions(); L=[]
for k,x in r.items():
    if isinstance(x,str): L.append((9e8,k,x[-120:])); continue
    ob=Object(x)
    for n,sec,st,sz in ob.functions():
        if n==f'.fn_{A:08x}':
            v=R.score(ob.section_bytes(sec)[st:st+sz],o.read(A,F[A]),reloc_masks(ob,sec,st,sz)); L.append((0 if v[2] else v[0],k,sz))
L.sort(); print('\n'.join('%s %s %s'%x for x in L[:int(sys.argv[3]) if len(sys.argv)>3 else 12]))
