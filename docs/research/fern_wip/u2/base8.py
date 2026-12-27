exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
import bat
SY='''typedef long long s64;
static inline s64 sy1(u32 k, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline s64 sy2(u32 k, u64 a, u64 b) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline s64 sy4(u32 k, u64 a, u64 b, u64 c, u64 d) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r5 __asm__("5") = c; register u64 r6 __asm__("6") = d; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r5), "+r"(r6), "+r"(r11) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
'''
def LL(g,b,k,src,l,fmt,*a): return 'if (%s[0] & %s) fn_%s(%s[0], "d:/prj/sgx/newsgsys/source/%s", %d, "%s"%s);'%(g,b,k[0],k[1],src,l,fmt,''.join(', '+x for x in a))
def EE(src,l,fmt,*a): return LL('g_0141b690_','1',('00aa5d44','g_0143156c_'),'sgx/'+src,l,fmt,*a)
def WW(src,l,fmt,*a): return LL('g_0141b690_','2',('00aa5d44','g_01431570_'),'sgx/'+src,l,fmt,*a)
def SF(src,l,fmt,*a): return LL('g_0141c3d0_','1',('00ab5c10','g_014324a8_'),'sgsfile/'+src,l,fmt,'g_014324b0_[0]',*a)
DL='extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);\n'
DS='extern int g_0141c3d0_[]; extern void *g_014324a8_[], *g_014324b0_[]; extern "C" void fn_00ab5c10(void*, const char*, int, const char*, ...);\n'
def G(addr,sg,m,srcs,ret='void',w=350):
    """srcs: bodies with the current H, or (H,body) pairs; prints only the best"""
    v=[]
    for x in srcs:
        h,b=x if isinstance(x,tuple) else (H,x)
        v.append('#include "wkc2.h"\n'+h+'%s f(%s) { %s }\n// as ._Z1f%s %s\n'%(ret,sg,b,m,addr))
    sc,D=bat.score(addr,v); i=sc.index(min(sc)); k='%s/keep/hj_%s.cpp'%(S,addr)
    print('==',addr,sc[:16],'best',i,sc[i])
    if sc[i]==0: open('%s/gm/u2_%s.cpp'%(S,addr),'w').write(v[i])
    else:
        if sc[i]==999: print([l for l in str(D.get(i, D)).split('\n') if 'rror' in l][:3])
        elif i in D: bat.show(addr,D[i],w)
        try: old=bat.score(addr,[open(k).read()])[0][0] if os.path.exists(k) else 998
        except Exception: old=998
        if sc[i]<old: open(k,'w').write(v[i])
    return sc[i]

_G=G
def G(addr,sg,m,srcs,ret='void',w=350):
    r=_G(addr,sg,m,srcs,ret,w)
    if 0<r<=60:
        import rt2
        k='%s/keep/hj_%s.cpp'%(S,addr); v=rt2.variants(open(k).read(),300)
        if v:
            s,D=bat.score(addr,v); q=min(s)
            if q<r:
                print('   rt:',r,'->',q); bat.show(addr,D[s.index(q)],w) if q else 0
                open(k if q else '%s/gm/u2_%s.cpp'%(S,addr),'w').write(v[s.index(q)]); r=q
    return r
