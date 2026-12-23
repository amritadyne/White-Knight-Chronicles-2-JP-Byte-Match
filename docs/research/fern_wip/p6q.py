import p6p; from p6p import *
PP=dict(C); C.clear()
s=PP['00c734b0'][0][1].replace('n = 0; p = 0; }','p = 0; n = 0; }')
C['00c734b0']=[('a',s)]
C['00c737c8']=[('a',s.replace('00c734b0','00c737c8').replace('D0Ev','D1Ev').replace(' void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 52); }',''))]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'])
    try: go(a,it,3,45)
    except Exception as e: print(a,'EXC',str(e)[:200])
