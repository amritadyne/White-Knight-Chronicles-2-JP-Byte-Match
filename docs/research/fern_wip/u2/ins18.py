from ins17 import *
X.clear(); s7=open(S+'/s7.cpp').read()
L=I+'\n            reset(e);\n            e++;\n            (e - 1)->next = index(e);\n        }'
assert s7.count(L)==1
B='reset(e); e++; (e - 1)->next = index(e);'
FL_={'do':'if (size - 1 > 0) { int i = 0; do { %s i++; } while (i < size - 1); }'%B,
'do2':'int i = 0; if (i < size - 1) { do { %s i++; } while (i < size - 1); }'%B,
'br':'for (int i = 0; ; i++) { if (i >= size - 1) break; %s }'%B,
'br2':'int i = 0; while (true) { if (i >= size - 1) break; %s i++; }'%B,
'do3':'if (size > 1) { int i = 0; do { %s i++; } while (i < size - 1); }'%B,
'pre':'for (int i = 0; i < size - 1; ) { ++i; %s }'%B,
'comma':'for (int i = 0; i < size - 1; i++, e++) { reset(e); e->next = index(e + 1); }',
'nx':'for (int i = 0; i < size - 1; i++) { cache_entry* p = e; reset(p); e++; p->next = index(e); }',
'nx2':'for (int i = 0; i < size - 1; i++) { reset(e); cache_entry* p = e++; p->next = index(e); }'}
for k,v in FL_.items(): X[k]=rp(s7,(L,v))
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for z in sorted(ex.map(st,X),key=lambda z:(z[0]))[:30]: print(*z)
