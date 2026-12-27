from gt import *
exec(open(S+'/g20.py').read().split("\nV('00dcd51c',[h.rep")[0].split('from gt import *',1)[1])
def nb(x):
    i=x.index('  {\n'); j=x.rindex('  }\n  END'); return x[:i]+x[i+4:j]+x[j+4:]
def L_(h): return h.replace('const hkpCollisionInput&, hkpCdPointCollector&, hkpCdPointCollector*)','const LInput&, hkpCdPointCollector&, hkpCdPointCollector*)').replace('struct hkpCollisionInput;','struct hkpCollisionInput; struct LInput;')
def P_(h): return h.replace('const hkpCollisionInput&, hkResult&)','const PInput&, hkResult&)').replace('struct hkpCollisionInput;','struct hkpCollisionInput; struct PInput;')
V('00dcd51c',[L_(h)+nb(l).replace('const hkpCollisionInput&','const LInput&') for h in Hl+[H]]+[h+nb(l) for h in Hl],show=1500)
V('00dcdae4',[P_(h)+nb(x).replace('const hkpCollisionInput&','const PInput&') for h in Hs+[H] for x in P2],show=1500)
