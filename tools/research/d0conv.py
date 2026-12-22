"""Turn a destroy_ D2/D1 file into an out-of-line destructor that also emits
D0 (with hkReferencedObject's class operator delete) and any thunks.
usage: d0conv.py <src file> <Class> <D2 addr> <D1 addr> <D0 addr> <out file>
           [thunk:N:D0addr:D1addr ...]
The class's inline `~Class() {...}` becomes `virtual ~Class();` defined out
of line; the class must already declare a key-function virtual first."""
import re, sys
src, cls, d2, d1, d0, out = sys.argv[1:7]
th = [t.split(':') for t in sys.argv[7:]]
s = open(src).read()
mlen = '%d%s' % (len(cls), cls)
s = s.replace('struct hkBaseObject {', '''extern "C" void fn_00c8f930(void* mem, void* p, int numBytes, int cls);
struct tlsr_d0 { void* f_0; };
extern __thread tlsr_d0 tls_%s_0;
struct hkBaseObject {''' % d0, 1)
s = s.replace('    virtual void calcContentStatistics(void* collector, const void* cls) const;\n',
              '''    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void operator delete(void* p)
    {
        hkReferencedObject* b = static_cast<hkReferencedObject*>(p);
        fn_00c8f930(tls_%s_0.f_0, p, b->m_memSizeAndFlags, 40);
    }
''' % d0, 1)
m = re.search(r'\n    (virtual )?~%s\(\)\s*\{' % re.escape(cls), s)
assert m, 'inline dtor not found'
i = m.end() - 1; depth = 0
for j in range(i, len(s)):
    if s[j] == '{': depth += 1
    elif s[j] == '}':
        depth -= 1
        if depth == 0: break
body = s[i:j + 1]
k = j + 1
if s[k:k + 1] == '\n': k += 1
s = s[:m.start() + 1] + s[k:]
# the class definition ends at the first "\n};\n" after where the dtor was;
# declare the destructor last so the key function stays the first virtual
e = s.index('\n};\n', m.start())
s = s[:e] + '\n    virtual ~%s();' % cls + s[e:e + 4] + '%s::~%s()\n%s\n' % (cls, cls, body) + s[e + 4:]
s = re.sub(r'// The D2 and D1 destructors.*?\n(?=// as)', '', s, flags=re.S)
s = re.sub(r'void destroy_[0-9a-f]+\([^\n]*\)\n\{\n.*?\n\}\n', '', s, flags=re.S)
s = re.sub(r'void destroy_[0-9a-f]+\(.*\n', '', s)
s = re.sub(r'// as \._Z16destroy_.*\n', '', s)
s += '// as ._ZN%sD2Ev %s\n// as ._ZN%sD1Ev %s\n// as ._ZN%sD0Ev %s\n' % (mlen, d2, mlen, d1, mlen, d0)
for n, a0, a1 in th:
    s += '// as ._ZThn%s_N%sD0Ev %s\n// as ._ZThn%s_N%sD1Ev %s\n' % (n, mlen, a0, n, mlen, a1)
open(out, 'w').write(s)
