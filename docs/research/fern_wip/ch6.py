import chain; from chain import *
Q={}
def two(xs,lv,**k):
    for x in xs.split(): Q[x]=sweep(x,lv,**k)
G3='struct Gm { int z; void* h; }; extern "C" { extern Gm* gm; void fn_00b794cc(void*, void*); }\n'
two('00b552c4 00b55798 00b55688',[['Op@8'],['f@68']],body=' fn_00b794cc(gm->h, f); ',pre=G3,alt=0)
two('00c810a0 00c80cb0',[['Ar@12','Ar@24'],['Op@48']],alt=0)
V='struct Vv { virtual ~Vv(); };\n'
two('00af1c10 00af1784 00af12e4',[['f@8','Ar@12','Ar@24'],['Op@36','Op@40']],alt=0,body=' if (f) delete (Vv*)f; ',pre=V)
Q={k:[(l,s.replace('void* f;','Vv* f;').replace('(Vv*)f','f')) for l,s in v] if k[:4]=='00af' else v for k,v in Q.items()}
two('00c7c308 00c7bbe8',[['Vd@12','Vd@24'],['Av12@36']],alt=0,pre='struct E { Op a; };\n')
def ex(xs):
  for x in xs.split():
    o=[]
    for l,s in sweep(x,[['Ar@48','Pn16@60','f@68']],alt=0): o.append((l,s.replace('void* f;','int zz; struct Ex { int z[5]; Pn<4> p; } ex[16];')))
    Q[x]=o
ex('00c70fe0 00c70d70')
two('00c7c184 00c7b228',[['Pn4@8','Pn64@16'],['Oq@28']],maxx=2,alt=0)
if __name__=='__main__': run({k:v for k,v in Q.items() if len(sys.argv)<2 or k in sys.argv[1:]},40)
