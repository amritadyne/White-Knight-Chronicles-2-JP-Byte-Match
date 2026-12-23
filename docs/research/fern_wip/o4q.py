import o4p; from o4p import *
OP=dict(C); C.clear()
C['00f2a1d0']=[(l,s.replace('00f29e60','00f2a1d0')) for l,s in OP['00f29e60'] if l=='a2']
v16=''.join(f'virtual void w{i}(); ' for i in range(16))
C['00dde958']=[(l+str(k),s.replace('struct X : RO { int z[2];',f'struct X : RO {{ int z[2]; {v16}') if k==0 else s.replace('struct X2 : X, A1 {',f'struct X2 : X, A1 {{ {v16}')) for l,s in OP['00dde958'] if l[0] in '24' for k in (0,1)]
s=OP['00f8b6d0']
C['00f8b6d0']=[(l,t.replace('fn_010574a4(FL*','fn_010574a4(void*').replace('FL f; }','FL f; ND* al() { ND* r = f.h; if (r) { f.n--; f.h = r->nx; return r; } return fn_010574a4(this, 1, 57); } }').replace('f_0->f.get()','f_0->al()')) for l,t in s if 'w' not in l]+[(l+'g',t.replace('fn_010574a4(FL*','fn_010574a4(void*').replace('FL f; }','FL f; ND* al() { FL& g = f; ND* r = g.h; if (r) { g.n--; g.h = r->nx; return r; } return fn_010574a4(this, 1, 57); } }').replace('f_0->f.get()','f_0->al()')) for l,t in s if 'w' not in l]
s=OP['00af79bc'][0][1]
C['00af79bc']=[(l,t.replace('struct Q { int a, b','struct Q { void* a; int b').replace('struct Q { void* a; int b, c;','struct Q { void* a; int b, c;')) for l,t in OP['00af79bc']]
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,30)
    except Exception as e: print(a,'EXC',str(e)[:200])
