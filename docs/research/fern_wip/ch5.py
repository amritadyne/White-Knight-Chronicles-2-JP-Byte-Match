import chain; from chain import *
Q={}
def two(xs,lv,**k):
    for x in xs.split(): Q[x]=sweep(x,lv,**k)
two('00c80b40 00c809c0',[['Pn4@8','Pn64@16','Op@28']],maxx=1)
two('00c7cc98 00c7cb4c',[['Op@12'],['Pn8@16']],maxx=1)
two('00c7c184 00c7b228',[['Pn4@8','Pn64@16','Oq@28']],maxx=2,alt=0)
G3='struct Gm { int z; void* h; }; extern "C" { extern Gm** gm; void fn_00b794cc(void*, void*); }\n'
two('00b552c4 00b55798 00b55688',[['Op@8'],['f@68']],body=' fn_00b794cc((*gm)->h, f); ',pre=G3,alt=0)
two('00c7f7d4 00c7fb80',[['Bf@8'],['Pn64@20','Pn48@28','Pn16@36','Pn64@44','Pn16@52','Op@60']],alt=0)
if __name__=='__main__': run({k:v for k,v in Q.items() if len(sys.argv)<2 or k in sys.argv[1:]},30)
