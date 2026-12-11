/* Cycle 272 (I-508): alphabet-free bound for PNI2 on the 24 crib seats.
   Relaxation: in a key class, seats (c, pt) need Ci[c] -/+ Pi[pt] inside a window of 2w+1 residues, with Ci, Pi INJECTIVE (any two
   permutations of Z26). Two distinct plain letters with the same cipher letter in one class therefore have distinct Pi values inside one
   window (and the same for distinct cipher letters with the same plain letter), so each letter of the bipartite seat graph of a class
   has at most b = 2w+1 distinct partners among the seats that fit. Relaxed load = sum over classes of the maximum number of seats
   (same (c,pt) pair counts every seat) in a subgraph with distinct-neighbour degree <= b: max-weight b-matching (min-cost flow).
   It is an upper bound on the load of every alphabet pair, sign and key (alphabets only add constraints). */
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#define NS 24
static const int POS[NS] = {21,22,23,24,25,26,27,28,29,30,31,32,33,63,64,65,66,67,68,69,70,71,72,73};
/* max weight b-matching on distinct pairs: pc[], pp[], pw[] (n pairs, weights). returns the total weight */
#define MAXN 60
#define MAXE 200
typedef struct { int to, cap, cost; } E;
static int mcf(int n, const int *pc, const int *pp, const int *pw, int b) {
    E e[MAXE]; int head[MAXN][MAXN]; int deg[MAXN]; int nn = 0; int idc[26], idp[26];
    for (int i = 0; i < 26; i++) { idc[i] = -1; idp[i] = -1; }
    int S = 0, T = 1; nn = 2; int ne = 0;
    memset(deg, 0, sizeof deg);
    #define ADD(u,v,CP,CS) do { e[ne].to=(v); e[ne].cap=(CP); e[ne].cost=(CS); head[u][deg[u]++]=ne; ne++; \
                                   e[ne].to=(u); e[ne].cap=0; e[ne].cost=-(CS); head[v][deg[v]++]=ne; ne++; } while(0)
    for (int i = 0; i < n; i++) {
        if (idc[pc[i]] < 0) { idc[pc[i]] = nn++; ADD(S, idc[pc[i]], b, 0); }
        if (idp[pp[i]] < 0) { idp[pp[i]] = nn++; ADD(idp[pp[i]], T, b, 0); }
        ADD(idc[pc[i]], idp[pp[i]], 1, -pw[i]);
    }
    int total = 0;
    for (;;) {
        int dist[MAXN], prevE[MAXN], inq[MAXN], q[MAXN * 8];
        for (int i = 0; i < nn; i++) { dist[i] = 1 << 28; prevE[i] = -1; inq[i] = 0; }
        dist[S] = 0; int qh = 0, qt = 0; q[qt++] = S; inq[S] = 1;
        while (qh != qt) {
            int u = q[qh]; qh = (qh + 1) % (MAXN * 8); inq[u] = 0;
            for (int k = 0; k < deg[u]; k++) { int id = head[u][k]; if (e[id].cap > 0 && dist[u] + e[id].cost < dist[e[id].to]) {
                dist[e[id].to] = dist[u] + e[id].cost; prevE[e[id].to] = id;
                if (!inq[e[id].to]) { inq[e[id].to] = 1; q[qt] = e[id].to; qt = (qt + 1) % (MAXN * 8); } } }
        }
        if (dist[T] >= 0) break;
        /* augment 1 unit (bottleneck of the path is >= 1; unit is enough because the middle edges have cap 1) */
        int v = T; while (v != S) { int id = prevE[v]; e[id].cap -= 1; e[id ^ 1].cap += 1; v = e[id ^ 1].to; }
        total += -dist[T];
    }
    return total;
}
/* load of one class: seats (c[j], pt[j]) j<m with degree bound b */
static int class_load(int m, const int *c, const int *p, int b) {
    int pc[NS], pp[NS], pw[NS], n = 0;
    for (int j = 0; j < m; j++) { int f = -1; for (int i = 0; i < n; i++) if (pc[i] == c[j] && pp[i] == p[j]) { f = i; break; }
        if (f >= 0) pw[f]++; else { pc[n] = c[j]; pp[n] = p[j]; pw[n] = 1; n++; } }
    int dc[26] = {0}, dp[26] = {0}, mx = 0;
    for (int i = 0; i < n; i++) { dc[pc[i]]++; dp[pp[i]]++; }
    for (int i = 0; i < 26; i++) { if (dc[i] > mx) mx = dc[i]; if (dp[i] > mx) mx = dp[i]; }
    if (mx <= b) return m;
    return mcf(n, pc, pp, pw, b);
}
/* out[order(2)][p-1(26)][w(4)] relaxed loads of text ct under frame S (carved idx = S[i]); order 0 = PT (class i mod p), 1 = carved */
void one(const int *ct, const int16_t *S, const int *pt, int *out) {
    int cs[NS], ss[NS];
    for (int j = 0; j < NS; j++) cs[j] = ct[S[POS[j]]];
    for (int o = 0; o < 2; o++) for (int p = 1; p <= 26; p++) {
        int key[NS];
        for (int j = 0; j < NS; j++) key[j] = (o == 0 ? POS[j] : S[POS[j]]) % p;
        int tot[4] = {0,0,0,0}; int done[NS]; memset(done, 0, sizeof done);
        for (int j = 0; j < NS; j++) if (!done[j]) {
            int m = 0, c[NS], q[NS];
            for (int k = j; k < NS; k++) if (key[k] == key[j]) { done[k] = 1; c[m] = cs[k]; q[m] = pt[k]; m++; }
            for (int w = 0; w < 4; w++) tot[w] += class_load(m, c, q, 2 * w + 1);
        }
        for (int w = 0; w < 4; w++) out[(o * 26 + p - 1) * 4 + w] = tot[w];
    }
    (void)ss;
}
/* max over frames for each of nT texts: mx[t][208], and argmax frame (first), nat[t][208] = number of frames reaching the max */
void scan(const int *cts, long nT, const int16_t *F, long nF, const int *pt, int *mx, long *arg, long *nat) {
    for (long t = 0; t < nT; t++) for (int k = 0; k < 208; k++) { mx[t*208+k] = -1; arg[t*208+k] = -1; nat[t*208+k] = 0; }
    #pragma omp parallel
    {
        int *lm = malloc(sizeof(int) * 208); long *la = malloc(sizeof(long) * 208); long *ln = malloc(sizeof(long) * 208);
        for (long t = 0; t < nT; t++) {
            for (int k = 0; k < 208; k++) { lm[k] = -1; la[k] = -1; ln[k] = 0; }
            #pragma omp for schedule(dynamic, 256)
            for (long f = 0; f < nF; f++) {
                int o[208]; one(cts + t * 97, F + f * 97, pt, o);
                for (int k = 0; k < 208; k++) { if (o[k] > lm[k]) { lm[k] = o[k]; la[k] = f; ln[k] = 1; } else if (o[k] == lm[k]) ln[k]++; }
            }
            #pragma omp critical
            for (int k = 0; k < 208; k++) {
                int *M = mx + t*208 + k; long *A = arg + t*208 + k; long *N = nat + t*208 + k;
                if (lm[k] > *M) { *M = lm[k]; *A = la[k]; *N = ln[k]; }
                else if (lm[k] == *M) { *N += ln[k]; if (la[k] < *A) *A = la[k]; }
            }
            #pragma omp barrier
        }
        free(lm); free(la); free(ln);
    }
}
