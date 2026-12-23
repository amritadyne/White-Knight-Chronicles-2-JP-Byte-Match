import q6; from q6 import *
s=dict(F['00b17db0'])['e00']; F.clear()
for r in ('bool',):
    F['00b17db0']=[(r,s.replace('extern "C" bool fn_00b142d4(void*, Rd*, stub_N*);\n',nt(r,'fn_00b142d4','void*, Rd*, void*')))]
if __name__=='__main__': main()
