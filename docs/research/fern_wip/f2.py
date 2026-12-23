exec(open(__import__('os').environ['S']+'/fam.py').read())
def st(a,sig,r='int'): return f'static __attribute__((ATT)) {r} stub_{a}({sig}) {{ asm(""); return ({r})1; }}\n'
R=lambda n,k='Rec':f'struct {k} {{ char b[{n}]; }};\n'
G='if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; '

solve(0x4adcb0,R(32)+'struct M_ { int state; char p[68]; void* heap; int pad[3]; Rec* list; NT n; int cur; };\n','int fn_004adcb0(Value* a)','if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); int n = fn_00041b4c(a); M->list = (Rec*)fn_00031c3c(h, n * sizeof(Rec), 16, 0); M->n = 0; M->cur = 0; if (M->list) { fn_00bc2f30(M->list, 0, n * sizeof(Rec)); M->n = n; } M->state = 6; return 1;')
for en in ('int','enum E1 { E_A, E_B = 29 }'):
  for k,o in enumerate(itertools.permutations(['M->state = (ST)29;','M->n = n;','M->cur = 0;'])):
    print(en[:4],k,end=' '); solve(0x453200,R(12)+en+';\n'*(en!='int')+('typedef int ST;\n' if en=='int' else 'typedef E1 ST;\n')+'struct M_ { ST state; void* heap; char p[84]; Rec* list; int n; int cur; };\n'.replace('ST ','ST '),'bool fn_00453200(Value* a)',G+'NT n = fn_00041b4c(a); u32 s = n * sizeof(Rec); M->list = (Rec*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->list, 0, s); '+' '.join(o),top=1)
MB=R(52)+'struct M_ { char p[48]; int heap; Rec* list; int n; int cur; int x; int state; };\n'
IN='void* h = fn_0037a39c(stub_%s(M), 0); NT n = fn_00041b4c(a); @M->list,h,n,Rec@ M->cur = 0; M->n = n;'
B1=['if (M->heap) { %s return 1; } return 0;','int ret = 0; if (M->heap) { %s ret = 1; } return ret;','bool ret = false; if (M->heap) { %s ret = true; } return ret;']
for b in B1:
  solve(0x48c4ec,MB,'int fn_0048c4ec(Value* a)','M->state = 4; '+b%(IN%'0048ba60'),st('0048ba60','M_* m','void*'),top=1)
  solve(0x49ec64,R(52)+'struct M_ { char p[80]; int heap; int n; int cur; Rec* list; char q[4058]; u8 state; };\n','int fn_0049ec64(Value* a)','M->state = 6; '+b%(IN%'0049d4b4'),st('0049d4b4','M_* m','void*'),top=1)
  solve(0x49ee5c,R(24)+'struct M_ { char p[48]; int heap; int n; int cur; Rec* list; char q[4090]; u8 state; };\n','int fn_0049ee5c(Value* a)','M->state = 5; '+b%(IN%'0049d4b4'),st('0049d4b4','M_* m','void*'),top=1)
for b in ('fn_00bc2f30(M->list, 0, n * sizeof(Rec));','fn_00bc2f30(M->list, 0, M->n * sizeof(Rec));'):
  solve(0x499890,R(92)+'struct M_ { void* heap; char p[28]; Rec* list; int n; };\n','int fn_00499890(Value* a)',G+'NT n = fn_00041b4c(a); @M->list,h,n,Rec@ M->n = n; '+b+' return 1;',top=1)
