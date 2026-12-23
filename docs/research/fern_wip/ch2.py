from chain import *
Q={}
def two(xs,lv,**k):
    for x in xs.split(): Q[x]=sweep(x,lv,**k)
two('00c820c4 00c8348c',[['Pn4@8']])
two('00c7c020 00c7b7ac',[['Op@12']],alt=0)
two('00c7caa8 00c7c8f8',[['Op@16']],alt=0)
two('00c64ef0 00c65078 00c84ee4 00c64820',[['Bf@8']])
two('00c657a4 00c656dc',[['Bf@52']])
two('00c70b60',[['Op@8','Av8@12']],alt=0)
two('00c7cc98 00c7cb4c',[['Op@12'],['Pn8@16']])
two('00b0c6b0 00b0c80c 00b0c578',[['Bf@8'],['Pn2@28']])
two('00b0c6b0 00b0c80c 00b0c578',[['Bf@8','Pn2@28']])
two('00c776d0 00c77a98 00c77e60 00c78228 00c77130 00c778c0 00c77c88 00c78050',[['Bf@8'],['Ar@24']],alt=0)
two('00c7f0e8 00c80258 00c7ef10 00c80450',[['Bf@8'],['Ar@224']],alt=0,maxx=3)
if __name__=='__main__': run({k:v for k,v in Q.items() if len(sys.argv)<2 or k in sys.argv[1:]})
