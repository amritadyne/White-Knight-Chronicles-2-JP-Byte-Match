from gt import *
exec(open(S+'/g20.py').read().split("\nV('00dcd51c',[h.rep")[0].split('from gt import *',1)[1])
def nb(x):
    i=x.index('  {\n'); j=x.rindex('  }\n  END'); return x[:i]+x[i+4:j]+x[j+4:]
def L_(h): return h.replace('const hkpCollisionInput&, hkpCdPointCollector&, hkpCdPointCollector*)','const LInput&, hkpCdPointCollector&, hkpCdPointCollector*)').replace('struct hkpCollisionInput;','struct hkpCollisionInput; struct LInput;')
def P_(h): return h.replace('const hkpCollisionInput&, hkResult&)','const PInput&, hkResult&)').replace('struct hkpCollisionInput;','struct hkpCollisionInput; struct PInput;')
gn='getNewAgent(n, b, in, t->mgr)'; assert gn in l and all(gn in x for x in P2)
def D(x): return x.replace(gn,'in.d->make(n, b, in, t->mgr)')
HF=[]
for h in Hl+[H]:
    HF+=[h,h.replace('hit = false; normal','earlyOut = 3.40282e+38f; hit = false; normal').replace('3.40282e+38f; earlyOut = 3.40282e+38f; } }','3.40282e+38f; } }')]
V('00dcd51c',[L_(h)+D(nb(l)).replace('const hkpCollisionInput&','const LInput&') for h in HF],show=1800)
V('00dcdae4',[P_(h)+D(nb(x)).replace('const hkpCollisionInput&','const PInput&') for h in Hs+[H] for x in P2],show=1500)
