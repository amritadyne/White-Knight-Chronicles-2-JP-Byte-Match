exec(open(__import__('os').environ['S']+'/m45.py').read().split("CALL={")[0])
X=['a','b','c','d','e','g']; SZ=dict(a=16,b=16,c=16,d=16,e=4,g=1)
fs=[];nms=[]
def one(p,how):
    n='cnt * %d'%SZ[p] if SZ[p]>1 else 'cnt'
    return {'dir':'if (%s) fn_0002b8ec(K(tag), %s, %s);'%(p,p,n),'pr':'if (%s) fp(%s, %d);'%(p,p,SZ[p]),'prt':'fq(%s, %d);'%(p,SZ[p]),'meth':'f%s_();'%p,'cn':'if (%s) fc(%s, %s);'%(p,p,n),'t':'if (%s) ft<%d>(%s);'%(p,SZ[p],p),'tt':'ftt<%d>(%s);'%(SZ[p],p)}[how]
IN='void fp(void*& p, u32 z) { fn_0002b8ec(K(tag), p, cnt * z); } void fq(void*& p, u32 z) { if (p) fn_0002b8ec(K(tag), p, cnt * z); } void fc(void*& p, const u32& n) { fn_0002b8ec(K(tag), p, n); } template <int Z> void ft(void*& p) { fn_0002b8ec(K(tag), p, cnt * Z); } template <int Z> void ftt(void*& p) { if (p) fn_0002b8ec(K(tag), p, cnt * Z); }'
for h0,h1,wh,ins,o,un in itertools.product(('dir','pr','prt','meth','t','tt'),('pr','prt','meth','t','tt','dir'),('base','der'),(0,1,2),(0,1),(0,1)):
    z='a = 0; b = 0; c = 0; d = 0; e = 0; g = 0;' if not un else 'g = 0; a = 0; b = 0; c = 0; d = 0; e = 0;'
    t='if (r) { fn_0002b8ec(K(tag), r, (cnt * 112) & ~15); r = 0; } '+('w = 0; tag = -1; ff = 0; cnt = 0;','ff = 0; cnt = 0; tag = -1; w = 0;')[o]
    me=' '.join('void f%s_() { %s }'%(p,one(p,'dir')) for p in X)
    b=' '.join(one(p,h0 if p=='a' else h1) for p in X)+' '+z
    st='struct Pb { u32 v; u32 ff; u32 cnt; int tag; Rec* r; u32 w; %s void go0() { %s } };\nstruct P : Pb { void *a, *b, *c, *d, *e, *g; %s %s void ar() { %s } void go() { %s } };\n'%(IN if wh=='base' else '',t,IN if wh=='der' else '',me,b,('ar(); go0();','ar(); '+t,b+' go0();')[ins])
    fs.append(KK[0]+'\n'+KB+st+'extern "C" void @(P* p) { p->go(); }\n'); nms.append((h0,h1,wh,ins,o,un))
r=go('00bddfa8',[W+f for f in fs],D=60,th=2,out=S+'/h_00bddfa8.cpp'); print(nms[r[1]])
