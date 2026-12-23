exec(open(__import__('os').environ['S']+'/fam.py').read())
def st(a,sig,r='int'): return f'static __attribute__((ATT)) {r} stub_{a}({sig}) {{ asm(""); return ({r})1; }}\n'
R=lambda n,k='Rec':f'struct {k} {{ char b[{n}]; }};\n'
G='if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; '

MB=R(52)+'struct M_ { char p[48]; void* heap; Rec* list; int n; int cur; int x; int state; };\n'
IN='void* h = fn_0037a39c(stub_%s(M), 0); NT n = fn_00041b4c(a); @M->list,h,n,Rec@ M->n = n; M->cur = 0;'
B1=['if (!M->heap) return 0; %s return 1;','if (M->heap) { %s return 1; } return 0;','int ret = 0; if (M->heap) { %s ret = 1; } return ret;','bool ret = false; if (M->heap) { %s ret = true; } return ret;']
for b in B1:
  solve(0x48c4ec,MB,'int fn_0048c4ec(Value* a)','M->state = 4; '+b%(IN%'0048ba60'),st('0048ba60','M_* m','void*'),top=1)
  solve(0x49ec64,R(52)+'struct M_ { char p[80]; void* heap; int n; int cur; Rec* list; char q[4058]; u8 state; };\n','int fn_0049ec64(Value* a)','M->state = 6; '+b%(IN%'0049d4b4'),st('0049d4b4','M_* m','void*'),top=1)
  solve(0x49ee5c,R(24)+'struct M_ { char p[48]; void* heap; int n; int cur; Rec* list; char q[4090]; u8 state; };\n','int fn_0049ee5c(Value* a)','M->state = 5; '+b%(IN%'0049d4b4'),st('0049d4b4','M_* m','void*'),top=1)
