import sys; exec(open(__import__('os').environ['S']+'/x119.py').read().split('# 00c93590')[0])
a='00e05118'; t=open(S+'/keep/hj_00e05118.cpp').read()
F='void f(void* p, Fl f) { new (p) Sm(f); }\n// as ._Z1fPv2Fl 00e05118\n'; assert F in t
fl='struct Fl { int f; };'; O=[]
for f2 in [fl,'struct Fl { int f; Fl() {} };','struct Fl { int f; Fl() : f(0) {} };','struct Fl { char f; };','typedef int Fl;','struct Bo { char b; Bo() {} Bo(bool x) : b(x) {} }; struct Fl { Bo f; };']:
  for pr in ['Fl f','const Fl& f']:
    m='2Fl' if f2[:6]=='struct' else 'i'
    if pr!='Fl f': m='RK'+m
    if m=='RKi': m='RKi'
    u=t.replace(F,'').replace(fl,f2).replace('(Fl f)','(%s)'%pr).replace('WO(Fl)','WO(%s)'%pr[:-2])
    for g in ['void f(void* p, %s) { new (p) Sm(f); }\n// as ._Z1fPv%s 00e05118\n','void f(Sm* p, %s) { new (p) Sm(f); }\n// as ._Z1fP2Sm%s 00e05118\n','void* f(void* p, %s) { return new (p) Sm(f); }\n// as ._Z1fPv%s 00e05118\n','void f(unsigned p, %s) { new ((void*)p) Sm(f); }\n// as ._Z1fj%s 00e05118\n','void f(void* p, %s) { Sm* q = new (p) Sm(f); }\n// as ._Z1fPv%s 00e05118\n']:
        O.append(u+g%(pr,m))
    if m[-1]!='i': O.append(u+'void f(void* p, int i) { Fl f; %s = i; new (p) Sm(f); }\n// as ._Z1fPvi 00e05118\n'%('f.f' if 'Bo' not in f2 else 'f.f.b'))
r=[];D=[]
for i in range(0,len(O),40): x,d=bat.score(a,O[i:i+40]); r+=x
print(r); k=min(range(len(r)),key=lambda i:r[i]); 
if r[k]<20: go(a,[O[k]])
