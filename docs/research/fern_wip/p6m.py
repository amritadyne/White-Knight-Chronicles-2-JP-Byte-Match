import p6l; from p6l import *
PH=dict(C); C.clear()
s=open(S+'/hkok/00ca04a0.cpp').read()
A=s.index('char* q = b;'); B=s.index('t->s->wr(b, k);')
n8='char* q = b; char* r = b + 7; char* a1 = b + 1; char* a6 = b + 6; char* a2 = b + 2; char* a5 = b + 5; char* a3 = b + 3; char* a4 = b + 4; for (int i = 0; i < h; i++) { sw(*q, *r); q = r + 1; r += 8; sw(*a1, *a6); a1 += 8; a6 += 8; sw(*a2, *a5); a2 += 8; a5 += 8; sw(*a3, *a4); a3 += 8; a4 += 8; } '
t=(s[:A]+n8+s[B:]).replace('n * 4','n * 8').replace('rem / 4','rem / 8').replace('h = 128','h = 64').replace('extern "C" void fn_00ca04a0',SW+'extern "C" void fn_00ca04a0')
for a in ('00ca0220','00ca0678','00ca11a8'): C[a]=[('a',t.replace('00ca04a0',a))]
C['00e72de8']=[('a',PH['00e72b78'][0][1].replace('00e72b78','00e72de8'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(HK)
    try: go(a,it,4,50)
    except Exception as e: print(a,'EXC',str(e)[:200])
