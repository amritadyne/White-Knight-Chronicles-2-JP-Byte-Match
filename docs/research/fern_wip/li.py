exec(open(__import__('os').environ['S']+'/g64.py').read().split('for a,o,m,l,sz in')[0])
MM=HE+'struct Rec { int a, b; u32 c; bool d; };\nextern "C" u32 fn_0003f3ec(char*, char*);\n'+L('M_','344 void* ok','360 Rec* recs','364 u32 n','368 u32 cur')
BQ='int x = IV(P++); int y = IV(P++); char* s = fn_00041bd0(P); Rec* r = &M->recs[M->cur]; r->a = x; r->b = y; r->c = fn_0003f3ec(s, s); r->d = 0; M->cur++;'
NN={'nest':'int ret = 0; COPY if (M->ok and M->recs and M->n and M->cur < M->n) { BB ret = 1; } return ret;','nest2':'int ret = 0; if (M->ok) { if (M->recs) { if (M->n) { if (M->cur < M->n) { COPY BB ret = 1; } } } } return ret;'}
for sig,cp in (('Value* a',''),('void* a','Value* P = (Value*)a;'),('u32 a','Value* P = (Value*)a;'),('int a','Value* P = (Value*)a;'),('long long a','Value* P = (Value*)(u32)a;'),('u64 a','Value* P = (Value*)(u32)a;')):
  for k,b in NN.items():
   for rt in ('int','bool','u32','long long'):
    q=b.replace('COPY',cp).replace('BB',BQ).replace('int ret',rt+' ret'); q=q if cp else q.replace('P++','a++').replace('(P)','(a)')
    print(sig,k,rt,end=' '); go1(0x48590c,MM,sig,q.replace('P++','p++').replace('(P)','(p)').replace('* P','* p'))
