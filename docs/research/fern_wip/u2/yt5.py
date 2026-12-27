from alt import *
g=lambda a: open(S+'/gm/u2_%s.cpp'%a).read()
for a,b in (('00abf994','00abfb34'),('00abf810','00abfff4')): run(b,[g(a).replace(a,b)],300)
s=g('00abf994')
s=s.replace('stub_00abf44c(Da*, void*, void*, void*, void*)','stub_00abf44c(Da*, void*, void*, int, void*)').replace('stub_00abf44c(p, e, g, k, l)','stub_00abf44c(p, e, g, 1, &k)').replace('u8 d, void* k, void* l)','u8 d, void* k)').replace('hS2_S2_','hS2_')
for b in ('00abfcd4','00abfe64'): run(b,[s.replace('00abf994',b)],500)
