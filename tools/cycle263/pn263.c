/* Cycle 263 (case 248, PREREG263, I-492): periodic key (+) near-identity key with TWO alphabets (Quagmire I / II / IV) on the
   24 crib seats. Generalises pn260.c: seat offset d = Ci[c] -/+ Pi[pt] with a plain-side map Pi and a cipher-side map Ci per pair.
   Per frame S (PT position i carved at S[i]), pair q, sign g (0: d = Ci[c]-Pi[p]; 1: d = Ci[c]+Pi[p]), order o (0 PT order:
   class = POS[j] mod p; 1 carved order: class = S[POS[j]] mod p), p 1..26, w 0..3: load = sum over classes of the max number of
   class seats inside one circular window of width 2w+1 (anchored on a seat). Same-class pairs are enumerated from class lists. */
#include <stdint.h>
#include <string.h>
#define NS 24
static const int POS[NS] = {21,22,23,24,25,26,27,28,29,30,31,32,33,63,64,65,66,67,68,69,70,71,72,73};

/* out[q][g][o][p-1][w] */
static void frame_loads(const int *ct, const int16_t *S, int nq, const int *Pi, const int *Ci, const int *pt, int *out) {
  int s[NS];
  for (int j = 0; j < NS; j++) s[j] = S[POS[j]];
  int d[64][NS];                       /* index q*2+g */
  for (int q = 0; q < nq; q++)
    for (int j = 0; j < NS; j++) {
      int c = Ci[q*26 + ct[s[j]]], pp = Pi[q*26 + pt[j]];
      d[q*2][j] = (c - pp + 26) % 26; d[q*2+1][j] = (c + pp) % 26;
    }
  for (int o = 0; o < 2; o++)
    for (int p = 1; p <= 26; p++) {
      int cls[NS], na = 0, ia[NS*NS], it[NS*NS];     /* ordered same-class pairs (a, t) incl. a == t */
      for (int j = 0; j < NS; j++) cls[j] = (o == 0 ? POS[j] : s[j]) % p;
      for (int a = 0; a < NS; a++) for (int t = 0; t < NS; t++) if (cls[t] == cls[a]) { ia[na] = a; it[na] = t; na++; }
      for (int v = 0; v < 2*nq; v++) {
        int best[26][4]; memset(best, 0, sizeof best);
        int cnt[NS][4]; memset(cnt, 0, sizeof cnt);
        for (int m = 0; m < na; m++) {
          int a = ia[m], t = it[m];
          int df = (d[v][t] - d[v][a] + 26) % 26;
          if (df <= 6) { cnt[a][3]++; if (df <= 4) { cnt[a][2]++; if (df <= 2) { cnt[a][1]++; if (df == 0) cnt[a][0]++; } } }
        }
        for (int a = 0; a < NS; a++) for (int w = 0; w < 4; w++) if (cnt[a][w] > best[cls[a]][w]) best[cls[a]][w] = cnt[a][w];
        for (int w = 0; w < 4; w++) { int L = 0; for (int c = 0; c < p; c++) L += best[c][w]; out[(((v)*2 + o)*26 + (p-1))*4 + w] = L; }
      }
    }
}

void one(const int *ct, const int16_t *S, int nq, const int *Pi, const int *Ci, const int *pt, int *out) {
  frame_loads(ct, S, nq, Pi, Ci, pt, out);
}

/* scan all frames: mx/cnt/arg each [nq*2][2][26][4] (v = q*2+g) */
void scan(const int *ct, const int16_t *F, long n, int nq, const int *Pi, const int *Ci, const int *pt, int *mx, long *cnt, long *arg) {
  const int M = nq*2*2*26*4;
  for (int k = 0; k < M; k++) { mx[k] = -1; cnt[k] = 0; arg[k] = -1; }
  #pragma omp parallel
  {
    int *lmx = (int*)__builtin_alloca(sizeof(int)*M), *o = (int*)__builtin_alloca(sizeof(int)*M);
    long *lcnt = (long*)__builtin_alloca(sizeof(long)*M), *larg = (long*)__builtin_alloca(sizeof(long)*M);
    for (int k = 0; k < M; k++) { lmx[k] = -1; lcnt[k] = 0; larg[k] = -1; }
    #pragma omp for schedule(static)
    for (long f = 0; f < n; f++) {
      frame_loads(ct, F + f*97, nq, Pi, Ci, pt, o);
      for (int k = 0; k < M; k++) {
        if (o[k] > lmx[k]) { lmx[k] = o[k]; lcnt[k] = 1; larg[k] = f; }
        else if (o[k] == lmx[k]) { lcnt[k]++; if (f < larg[k]) larg[k] = f; }
      }
    }
    #pragma omp critical
    for (int k = 0; k < M; k++) {
      if (lmx[k] > mx[k]) { mx[k] = lmx[k]; cnt[k] = lcnt[k]; arg[k] = larg[k]; }
      else if (lmx[k] == mx[k]) { cnt[k] += lcnt[k]; if (larg[k] < arg[k]) arg[k] = larg[k]; }
    }
  }
}
