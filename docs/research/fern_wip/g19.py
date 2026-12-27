from gt import *
G='/home/user/land/src/game/'
t=open(G+'hkpBvAgent_closest.cpp').read(); i=t.index('extern "C" void fn_00dcd810'); H,B=t[:i],t[i:]
l=B.replace('fn_00dcd810','fn_00dcd51c').replace('hkpCdPointCollector& o)','hkpCdPointCollector& o, hkpCdPointCollector* st)').replace('getClosestPoints(n, b, in, o)','linearCast(n, b, in, o, st)').replace('hkpFlagCdBodyPairCollector c;','ClosestCollector c;').replace('getPenetrations(n, b, in, c)','linearCast(n, b, in, c, &c)')
p=B.replace('fn_00dcd810','fn_00dcdae4').replace('hkpCdPointCollector& o)','hkResult& o)').replace('getClosestPoints(n, b, in, o)','processCollision(n, b, in, o)')
j=p.index('    }\n  }\n  END'); 
P2=[p[:j]+x+p[j+6:] for x in ['    } else if (t->child) { t->child->cleanup(o.owner); t->child = 0; }\n','    } else { if (t->child) { t->child->cleanup(o.owner); t->child = 0; } }\n']]
V('00dcd51c',[H+l])
V('00dcdae4',[H+x for x in P2])
