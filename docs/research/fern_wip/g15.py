from g14 import *
import itertools
def E(s):
    o=[]
    for t in s:
        a=t.replace('ri(const hkTransform& t, vector float v) {','ri(const hkTransform& t, const hkVector4& p) { vector float v = p.v;').replace('in.path.v)','in.path)')
        b=t.replace('ri(const hkTransform& t, vector float v) {','ri(const hkTransform& t, const hkVector4& p) {').replace('vec_splat(v,','vec_splat(p.v,').replace('in.path.v)','in.path)')
        c=t.replace('{ vector float d = ri(','{ const hkVector4& p = in.path; vector float d = ri(').replace('in.path.v)','p.v)')
        o+=[a,b,c]
        for q in (a,b):
            o.append(q.replace('{ vector float d = ri(','{ hkVector4 d1; d1.v = ri(').replace('vector float z = z4();','vector float d = d1.v; vector float z = z4();'))
    return o
V('00da58d0',E(lin('00da58d0',0)),show=1500); V('00dac3a8',E(lin('00dac3a8',1)),show=300)
