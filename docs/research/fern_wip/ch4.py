import chain; from chain import *
Q={}; chain.PK[:]=['Pn','Pm','Pa','Pb','Pc']
def two(xs,lv,**k):
    for x in xs.split(): Q[x]=sweep(x,lv,**k)
two('00c7caa8 00c7c8f8',[['Op@16']],maxx=4)
G='extern "C" { extern void* gv; void %s(void*, void*); }\n'
for x,f in (('00c7d094','fn_00b7b63c'),('00c7d21c','fn_00b7b63c'),('00c7dc84','fn_00b791c8'),('00c7dfb8','fn_00b791c8')):
    two(x,[['Bf@8'],['f@16']],body=' if (f) %s(gv, f); '%f,pre=G%f,alt=0)
two('00c624e0 00c6232c',[['Op@8','Of@12','Op@20','Op@24']],maxx=3)
G2='extern "C" { extern void* gv; void fn_00b79238(void*, void*); void fn_00b7a1d4(void*, void*); }\n'
two('00c7de0c 00c7dafc',[['Bf@8'],['f@16','g@20']],body=' if (f) fn_00b79238(gv, f); if (g) fn_00b7a1d4(gv, g); ',pre=G2,alt=0)
two('00c7c184 00c7b228',[['Pn4@8','Pn64@16','Oq@28']])
two('00c7cc98',[['Op@12'],['Pn8@16']],maxx=1)
two('00c80b40',[['Pn4@8','Pn64@16','Op@28']],maxx=1)
if __name__=='__main__': run({k:v for k,v in Q.items() if len(sys.argv)<2 or k in sys.argv[1:]},22)
