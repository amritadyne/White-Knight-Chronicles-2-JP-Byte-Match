import nv8; from nv8 import *
F.clear()
b=open(os.environ['S']+'/hkok/00b840cc.cpp').read(); 
z+='struct Gm { u32 x[5]; void* p20; }; extern Gm gm __asm__("lbl_01551b58"); extern void* gv __asm__("lbl_01551ac4");\n'
for ct in ('gc = 0; i = 0;','i = 0; gc = 0;',': gc(0), i(0)'):
 for gp in range(4):
  for ck in range(3):
   for lt in ('int','u32'):
    c2='inline Tx() '+(ct+' {}' if ct[0]==':' else '{ %s }'%ct)
    tx='struct Tx { D8 d; u8 u[28]; u8 y[32]; void* gc; u32 en; u32 i; %s inline void rs() { fn_00bc80a0(u, 255, 28); %s} inline void in(void* c, u32 k) { %srs(); } };\n'%(c2,CY[0],OR[1])
    ini='for (%s i = 0; i < 8; i++) a[i].in(c, i); w1288 = 1; fn_00bc80a0(h, 255, 32); '%lt
    G='gm.p20 = gv; '
    body=[G+'rs(); ','rs(); ','c = p; '+G+'rs(); ',G+'c = p; rs(); '][gp]
    il=': c(p) ' if gp<2 else ''
    t='struct T { void* c; Tx a[8]; u8 h[68]; u32 w1288; inline void rs() { %s} T(void* p); };\nT::T(void* p) %s{ %s}'%(ini.replace('for','%sfor'%(G if gp==1 else '')),il,body)
    if ck: 
        if ck==2: continue
        t=t.replace('Tx a[8]; u8 h[68];','Tx a[8]; u32 h[8]; u8 h9[36];')
    K('00b847c4','T','Pv',z+tx+t)
if __name__=='__main__': r=par('00b847c4',F['00b847c4'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])
