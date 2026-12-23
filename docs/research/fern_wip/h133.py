from h69 import *
T={}
b=open('build/try/ke/s_h.cpp').read(); h='G* m = M; bool ret = false; if (stub_0045e48c(m)) { '; assert h in b
b=b.replace('extern G* M;','extern G* M;\nstatic inline bool truth(bool b) { return b; }')
H=['G* m = M; RT ret = 0; if (OK) { ','G* m = M; RT ret; TT ok = CALL; ret = 0; if (ok) { ','G* m = M; TT ok = CALL; RT ret = 0; if (ok) { ','RT ret = 0; G* m = M; TT ok = CALL; if (ok) { ','RT ret = 0; if (OKM) { ','G* m = M; TT ok = CALL; RT ret = 0; if (ok != 0) { ','G* m = M; TT ok = CALL; RT ret = 0; if (truth(ok)) { ','G* m = M; TT ok = CALL; RT ret = 0; if ((ok & 0xff) != 0) { ','G* m = M; RT ret = 0; if (truth(OK)) { ']
for (i,x),rt,tt,(ct,cc),fr in itertools.product(enumerate(H),('bool','u8','int'),('bool','u8','int'),(('bool',''),('int',''),('int','(u8)'),('u8',''),('int','(bool)')),('int','bool')):
    c=cc+'stub_0045e48c(m)'
    y=x.replace('OKM',cc+'stub_0045e48c(M)').replace('OK',c).replace('CALL',c).replace('RT',rt).replace('TT',tt)
    if ' ok = ' not in x and tt!='bool': continue
    z=b.replace(h,y).replace('ret = true;','ret = 1;').replace('bool stub_0045e48c(G* m) { bool r;',f'{ct} stub_0045e48c(G* m) {{ {ct} r;')
    if fr=='bool': z=z.replace('int fn_00462968()','bool fn_00462968()')
    T[f'{i}_{rt}_{tt}_{ct}{cc}_{fr}']=z
r=[];K=list(T)
for i in range(0,len(K),240): r+=E3(0x462968,{k:T[k] for k in K[i:i+240]})
r.sort(); print(len(r),[(x[0],x[1]) for x in r[:10]]); open('build/try/ke/s_i.cpp','w').write(T[r[0][1]])
