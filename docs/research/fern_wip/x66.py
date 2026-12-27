from alt2 import R
import itertools
A='m_20 = g_01557290;';B='m_40 = g_01557a80;';C='g_01557a4c = 1;'
o='m_40 = g_01557a80; m_20 = g_01557290; g_01557a4c = 1; At at = { 1, 1, "memserv" };'
L=[]
for D in (['At at = { 1, 1, "memserv" };'],['At at;','at.p = 1;','at.t = 1;','nm(at.n, "memserv");']):
    if len(D)==1:
        for p in itertools.permutations([A,B,C,D[0]]): L.append(' '.join(p))
    else:
        for p in itertools.permutations([A,B,C]+D[1:]): L.append('At at; '+' '.join(p))
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00c983b8.cpp').read()
for i in range(0,len(L),190): R('00c983b8',[(o,L[i:i+190])]) if o in open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00c983b8.cpp').read() else R('00c983b8',[(s,[s.replace(o,x) for x in L[i:i+190]])])
