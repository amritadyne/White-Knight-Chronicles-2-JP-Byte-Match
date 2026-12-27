import os,re,itertools
t=open(os.environ['S']+'/u2/e7.py').read()
exec(t[:t.index("E('00a53ea4'")]); H0=H
O=[]
for n,na in itertools.product(['int n','u32 n'],['char* b = (char*)__builtin_alloca(n + 1);']):
  for o in ['if (o) *o = e + 1; '+na,na+' if (o) *o = e + 1;']:
    O.append('char* e = fn_00bcdd30(a, c); if (e == 0) return 0; '+n+' = e - a; '+o+' fn_00bc8580(b, a, n); b[n] = 0; return fn_00ac8bac(b);')
    O.append('char* e = fn_00bcdd30(a, c); void* r = 0; if (e != 0) { '+n+' = e - a; '+o+' fn_00bc8580(b, a, n); b[n] = 0; r = fn_00ac8bac(b); } return r;')
for r,m in (('const char*','PKc'),('u32','j')):
    E('00ac8cf4','%s a, char** o, int c'%r,m+'PPci' if m!='j' else 'jPPci',[x.replace('(a, c)','((char*)a, c)').replace('e - a','e - (char*)a' if m!='j' else '(u32)e - a').replace('b, a,','b, (void*)a,') for x in O],'void*')
