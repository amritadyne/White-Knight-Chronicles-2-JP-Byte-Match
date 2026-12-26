import nt6; from nt6 import *
F.clear()
FQ=['u64 h = sc0(147); u64 t = tb(); u64 d = t - g.n2312; g.f76 = (double)d / (double)h; g.n2312 = t; ','u64 h = sc0(147); u64 t = tb(); u64 d = t - g.n2312; g.n2312 = t; g.f76 = (double)d / (double)h; ','u64 h = sc0(147); u64 t = tb(); g.f76 = (double)(t - g.n2312) / (double)h; g.n2312 = t; ','u64 h = sc0(147); u64 t = tb(); float r = (double)(t - g.n2312) / (double)h; g.n2312 = t; g.f76 = r; ']
for w,q,s_ in itertools.product(W,FQ,ST):
    C('00b7f518','v',z+'void f() { if (g.n2292) { g.n2292 = 0; return; } %s%sg.fl((void*)2); %sg.m.lk(); g.n2284 = 0; g.m.ul(); }'%(w,s_,q))
if __name__=='__main__': par('00b7f518',F['00b7f518'],90)
