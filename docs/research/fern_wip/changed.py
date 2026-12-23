# changed.py OLD_LIFT.py LIST OUT: functions whose lift differs from the old lift.py's
import sys,struct,importlib.util,multiprocessing; sys.path.insert(0,'tools'); from common import *; import lift
sp=importlib.util.spec_from_file_location('lift_old',sys.argv[1]); old=importlib.util.module_from_spec(sp); sp.loader.exec_module(old)
F=load_functions(); o=Original(); A=lift.arity_finder(o,F); B=old.arity_finder(o,F)
def one(a):
    w=struct.unpack(f'>{F[a]//4}I',o.read(a,F[a])); r=[]
    for m,ar in ((lift,A),(old,B)):
        try: r.append(m.lift(a,w,ar))
        except Exception as e: r.append(None)
    return a, bool(r[0]) and (not r[1] or r[0][1]!=r[1][1])
L=[int(l[:8],16) for l in open(sys.argv[2])] if sys.argv[2]!='all' else [a for a,z in F.items() if a<0xbd0000 and z%4==0 and z<1537]
with multiprocessing.Pool(3) as p: R=[a for a,x in p.imap_unordered(one,L,20) if x]
open(sys.argv[3],'w').write(''.join('%08x\n'%a for a in sorted(R,key=lambda a:F[a]))); print(len(R),sum(F[a]<=256 for a in R))
