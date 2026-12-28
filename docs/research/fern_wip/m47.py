exec(open(__import__('os').environ['S']+'/m45.py').read().split("CALL={")[0])
fs=[];nms=[]
IN='void fp(void*& p, u32 z) { fn_0002b8ec(K(tag), p, cnt * z & ~15); } void fpz(void*& p, u32 z) { fn_0002b8ec(K(tag), p, cnt * z & ~15); p = 0; } void fq(void*& p, u32 z) { if (p) { fn_0002b8ec(K(tag), p, cnt * z & ~15); p = 0; } }'
for h0,h1,z,lk,o,o2 in itertools.product(('dir','pr','pz','fq'),('dir','pr','pz','fq'),('w1 = 0; ob = 0;','ob = 0; w1 = 0;','w1 = 0;'),(0,1,2),('fn_00bdcd68(ob, K(10), ob);','Dl(K(10), ob);','Dl2(10, ob);','Dl3(ob, K(10));'),(0,1)):
    f=lambda h,p:{'dir':'if (%s) { fn_0002b8ec(K(tag), %s, cnt * 48 & ~15); %s = 0; }'%(p,p,p),'pr':'if (%s) { fp(%s, 48); %s = 0; }'%(p,p,p),'pz':'if (%s) fpz(%s, 48);'%(p,p),'fq':'fq(%s, 48);'%p}[h]
    if o2: o=o+' ob = 0; '
    else: o=o+' ob = 0;'
    lkk={0:'fn_00bc3a20(fn_00096b70()); if (ob->n) fn_00bc3c70(fn_00096b70(), ob); fn_00bc3a40(fn_00096b70());',1:'{ Lk l; if (ob->n) fn_00bc3c70(fn_00096b70(), ob); }',2:'cl();'}[lk]
    st='struct Lk { Lk() { fn_00bc3a20(fn_00096b70()); } ~Lk() { fn_00bc3a40(fn_00096b70()); } };\nstruct Pb { u32 v; u32 ff; u32 cnt; int tag; Rec* r; u32 w; %s void go0() { if (r) { fn_0002b8ec(K(tag), r, (cnt * 112) & ~15); r = 0; } ff = 0; cnt = 0; tag = -1; w = 0; } };\nstruct P : Pb { Ob* ob; void *a, *b; u32 w1; void cl() { %s } void ar() { if (ob) { %s %s } %s %s %s } void go() { ar(); go0(); } };\n'%(IN,'fn_00bc3a20(fn_00096b70()); if (ob->n) fn_00bc3c70(fn_00096b70(), ob); fn_00bc3a40(fn_00096b70());',lkk,o,f(h0,'a'),f(h1,'b'),z)
    if o2: st=st.replace('void ar() {','void ar0() {').replace('void go() { ar(); go0(); }','void ar() { ar0(); } void go() { ar(); Pb::go0(); }')
    fs.append(KK[0]+'\n'+KB+'struct Ob { u32 a, b; int n; };\nextern "C" { void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3a40(void*); void fn_00bc3c70(void*, void*); void fn_00bdcd68(void*, K, void*); }\nstatic inline void Dl(const K& k, Ob*& p) { fn_00bdcd68(p, k, p); }\nstatic inline void Dl2(int t, Ob*& p) { fn_00bdcd68(p, K(t), p); }\ntemplate <class T> inline void Dl3(T*& p, const K& k) { fn_00bdcd68(p, k, p); }\n'+st+'extern "C" void @(P* p) { p->go(); }\n'); nms.append((h0,h1,z,lk,o,o2))
r=go('00bde220',[W+f for f in fs],D=60,th=2,out=S+'/h_00bde220.cpp'); print(nms[r[1]])
if r[0]==0: open(S+'/q3/sg_00bde220.cpp','w').write('// Pool with a counted object and two parallel arrays: frees everything.\n'+r[3])
