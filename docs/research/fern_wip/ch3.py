from chain import *
Q={}
def two(xs,lv,**k):
    for x in xs.split(): Q[x]=sweep(x,lv,**k)
two('00c820c4 00c8348c',[['Pn4@8']])
two('00c7c020',[['Op@12']])
two('00c7caa8 00c7c8f8',[['Op@16']])
two('00c64ef0 00c65078 00c84ee4',[['Bf@8']])
two('00c657a4',[['Bf@52']])
two('00c7cc98 00c7cb4c',[['Op@12'],['Pn8@16']])
two('00b0c6b0 00b0c80c 00b0c578',[['Bf@8','Pn2@28']])
two('00c776d0 00c77a98 00c77e60',[['Bf@8'],['Ar@24']])
two('00c7f0e8 00c80258',[['Bf@8'],['Ar@224']],maxx=3)
two('00c816bc 00c81564',[['Pn4@24','Op@40','Op@48']])
two('00c79450 00c792e0',[['Op@8','Ar@12']])
G='extern "C" { extern void* gv; void %s(void*, void*); }\n'
for x,f in (('00c7d094','fn_00b7b63c'),('00c7d21c','fn_00b7b63c'),('00c7dc84','fn_00b791c8'),('00c7dfb8','fn_00b791c8')):
    two(x,[['Bf@8'],['Op@16']],alt=0,body='',pre='')
    t=[]
    for l,s in sweep(x,[['Bf@8'],['f@16']],body=' if (f) %s(gv, (void*)f); '%f,pre=G%f,alt=0): t.append((l,s))
    Q[x]=t
two('00c80b40 00c809c0',[['Pn4@8','Pn64@16','Op@28']])
two('00c7c184 00c7b228',[['Pn4@8','Pn64@16','Op@28']])
two('00c65c78 00c65df8',[['Bf@8'],['Bf@16']])
E8='struct E { Op a; int b; };\n'
two('00c7f2d8 00c7f478',[['Op@8','Op@12','Vd@16']],pre=E8)
two('00c624e0 00c6232c',[['Op@8','Of@12','Op@20','Op@24']])
two('00c624e0 00c6232c',[['Op@8'],['Of@12','Op@20','Op@24']])
two('00c80620 00c807d8',[['Bf@8'],['Of@16','Op@24']])
two('00c80620 00c807d8',[['Bf@8'],['Og@16','Op@20']])
two('00c79110 00c78f2c',[['Op@8','Vd@12']],pre='struct E { Op a, b; int c; };\n')
two('00c65884 00c65a6c',[['Bf@8'],['Av16@80','Av16@92']])
two('00c5f998',[['Ar@12','Ar@24']])
two('00c7e584 00c7e7bc',[['Bf@8'],['Pn16@16','Pn16@24','Op@32']])
two('00c7ea18 00c7ec80',[['Bf@8'],['Pn48@16','Pn48@24','Op@32']])
two('00b0cc3c 00b0ce78 00b0d0d8',[['Bf@8'],['Pn16@64','Ar@72']])
two('00c789a8 00c78c80',[['Bf@8'],['Vd@20']],pre='struct E { int z[13]; Bf a, b; };\n')
if __name__=='__main__': run({k:v for k,v in Q.items() if len(sys.argv)<2 or k in sys.argv[1:]})
