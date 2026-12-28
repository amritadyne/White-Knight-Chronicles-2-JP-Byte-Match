// hkAlgorithm's recursive quicksort, inlined into itself. Its shape was read with the help of the public Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkBool_00e3ced0 { char v; hkBool_00e3ced0() {} hkBool_00e3ced0(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct D_00e3ced0 { u32 a, b, c, d; };
// The number of declarations decides which registers GCC gives the inlined copies.
extern int d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23;
extern int d24, d25, d26, d27, d28, d29, d30, d31, d32, d33, d34, d35, d36, d37, d38, d39, d40, d41, d42, d43, d44, d45, d46, d47;
extern int d48, d49, d50, d51, d52, d53, d54, d55, d56, d57, d58, d59, d60, d61, d62, d63, d64, d65, d66, d67, d68, d69, d70, d71;
extern int d72, d73, d74, d75, d76, d77, d78, d79, d80, d81, d82, d83, d84, d85, d86, d87, d88, d89, d90, d91, d92, d93, d94, d95;
extern int d96, d97, d98, d99, d100, d101, d102, d103, d104, d105, d106, d107, d108, d109, d110, d111, d112, d113, d114, d115, d116, d117, d118, d119;
extern int d120, d121, d122, d123, d124, d125, d126, d127, d128, d129, d130, d131, d132, d133, d134, d135, d136, d137, d138, d139, d140, d141, d142, d143;
extern int d144, d145, d146, d147, d148, d149, d150, d151, d152, d153, d154, d155, d156, d157, d158, d159, d160, d161, d162, d163, d164, d165, d166, d167;
extern int d168, d169, d170, d171, d172, d173, d174, d175, d176, d177, d178, d179, d180, d181, d182, d183, d184, d185, d186, d187, d188, d189, d190, d191;
extern int d192, d193, d194, d195, d196, d197, d198, d199, d200, d201, d202, d203, d204, d205, d206, d207, d208, d209, d210, d211, d212, d213, d214, d215;
extern int d216, d217, d218, d219, d220, d221, d222, d223, d224, d225, d226, d227, d228, d229, d230, d231, d232, d233, d234, d235, d236, d237, d238, d239;
extern int d240, d241, d242, d243, d244, d245, d246, d247, d248, d249, d250, d251, d252, d253, d254, d255, d256, d257, d258, d259, d260, d261, d262, d263;
extern int d264, d265, d266, d267, d268, d269, d270, d271, d272, d273, d274, d275, d276, d277, d278, d279, d280, d281, d282, d283, d284, d285, d286, d287;
extern int d288, d289, d290, d291, d292, d293, d294, d295, d296, d297, d298, d299, d300, d301, d302, d303, d304, d305, d306, d307, d308, d309, d310, d311;
extern int d312, d313, d314, d315, d316, d317, d318, d319, d320, d321, d322, d323, d324, d325, d326, d327, d328, d329, d330, d331, d332, d333, d334, d335;
extern int d336, d337, d338, d339, d340, d341, d342, d343, d344, d345, d346, d347, d348, d349, d350, d351, d352, d353, d354, d355, d356, d357, d358, d359;
extern int d360, d361, d362, d363, d364, d365, d366, d367, d368, d369, d370, d371, d372, d373, d374, d375, d376, d377, d378, d379, d380, d381, d382, d383;
extern int d384, d385, d386, d387, d388, d389, d390, d391, d392, d393, d394, d395, d396, d397, d398, d399, d400, d401, d402, d403, d404, d405, d406, d407;
extern int d408, d409, d410, d411, d412, d413, d414, d415, d416, d417, d418, d419, d420, d421, d422, d423, d424, d425, d426, d427, d428, d429, d430, d431;
extern int d432, d433, d434, d435, d436, d437, d438, d439, d440, d441, d442, d443, d444, d445, d446, d447, d448, d449, d450, d451, d452, d453, d454, d455;
extern int d456, d457, d458, d459, d460, d461, d462, d463, d464, d465, d466, d467, d468, d469, d470, d471, d472, d473, d474, d475, d476, d477, d478, d479;
extern int d480, d481, d482, d483, d484, d485, d486, d487, d488, d489, d490, d491, d492, d493, d494, d495, d496, d497, d498, d499, d500;
template <class T> static inline T& el_(T* a, int i) { return a[i]; }
template <class T> static inline T* el_p(T* a, int i) { return a + i; }
template <class T> static inline const T& elc(const T* a, int i) { return a[i]; }
template <class T, class L> inline void quickSortRecursive(T* a, int d, int h, L less) { T m __attribute__((aligned(16))), e_; int i, j; begin: m = a[(d + h) >> 1]; i = h; j = d; do { while (less(*(a + j), m)) j++; while (less(m, *(a + i))) i--; if (i >= j) { if (i != j) { T& x = a[i]; T e = x; x = a[j]; a[j] = e; } i--; j++; }} while (j <= i); if (d < i) quickSortRecursive(a, d, i, less); if (j >= h) return; d = j; goto begin; }
template <class T, class L> static inline void quickSort(T* a, int n, L less) { if (n > 1) quickSortRecursive(a, 0, n - 1, less); }
bool cmpf_00e3ced0(const D_00e3ced0& a, const D_00e3ced0& b);
extern "C" void stub_00e3ced0(D_00e3ced0* a, int n) { quickSort(a, n, cmpf_00e3ced0); }
// as ._Z18quickSortRecursiveI10D_00e3ced0PFbRKS0_S2_EEvPT_iiT0_ 00e3ced0
