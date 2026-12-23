from h69 import *
src=open(os.environ['S']+'/h107.py').read()
T={}
for q,(b,c) in enumerate(itertools.product(['struct A { E e[128]; inline ~A() { stub_00528a04(this); } }; extern "C" void fn_00528a0c(A* a) { a->~A(); }','struct A { E e[128]; ~A(); }; A::~A() { stub_00528a04(this); }\nextern "C" void fn_00528a0c(A* a) { a->A::~A(); }','struct A { E e[128]; inline ~A() { stub_00528a04(this); } }; extern "C" void fn_00528a0c(A* a) { a->A::~A(); }'],['extern "C" { static __attribute__((noinline)) void stub_00528a04(A* a) { __asm__ volatile ("" : : "r"(a)); }\nstatic __attribute__((noinline)) void stub_00528a08(E* a) { __asm__ volatile ("" : : "r"(a)); } }\n','extern "C" { static __attribute__((noinline)) void stub_00528a04(A* a) { __asm__ volatile ("" : : "r"(a)); }\nvoid stub_00528a08(E* a) { __asm__ volatile ("" : : "r"(a)); } }\n'])):
  T[f'{q}']='#include "wkc2.h"\nstruct A; struct E; extern "C" { static void stub_00528a04(A* a) __attribute__((noinline)); '+('static ' if 'static __attribute__((noinline)) void stub_00528a08' in c else '')+'void stub_00528a08(E* a) __attribute__((noinline)); }\nstruct E { u32 a, b; inline ~E() { stub_00528a08(this); } };\n'+b+'\n'+c
sv(0x528a0c,T,6)
i=src.index("T={}\nfor rt,pt"); s=src[i:].replace("('int','short'),('int','short'),","('int','short','u32','P*'),('int','short'),").replace("{rt[0]}{pt[0]}","{rt}{pt}").replace("('G* t = *gg;','')","('int','u32','void*')").replace("{len(g)}","{g}").replace("int fn_0003f9e4(V*)","u32 fn_0003f9e4(V*)").replace("G*, int, int, int,","G*, {g}, {g}, {g},").replace("struct G;","struct G; struct P;")
s=s.replace("int a = fn","GG a = (GG)fn").replace("int b = fn","GG b = (GG)fn").replace("int c = fn","GG c = (GG)fn").replace("replace('CT',rt)","replace('CT',rt).replace('GG',g)")
W='#include "wkc2.h"\n'
exec(s)
