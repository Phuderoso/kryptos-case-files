/* Cycle 260 (case 245, PREREG260, I-476): periodic key (+) near-identity key on the 24 crib seats.
   For each frame S (PT position i carved at S[i]), tableau (Xi), sign (0 Vigenere/variant: d = Xi[c]-Xi[p];
   1 Beaufort: d = Xi[c]+Xi[p]), key order (0 PT order: class = POS[j] mod p; 1 carved order: class = S[POS[j]] mod p),
   period p 1..26 and window w 0..3: load = sum over classes of max_k #{seats in class : |d - k| <= w (circular)}.
   The max over k is attained by a window whose left edge sits on a seat's d, so it is counted anchor by anchor. */
#include <stdint.h>
#include <string.h>
#define NS 24
static const int POS[NS] = {21,22,23,24,25,26,27,28,29,30,31,32,33,63,64,65,66,67,68,69,70,71,72,73};

/* loads for one frame: out[sign][order][p-1][w] */
static void frame_loads(const int *ct, const int16_t *S, const int *Xi, const int *pt, int out[2][2][26][4]) {
  int d[2][NS], s[NS];
  for (int j = 0; j < NS; j++) {
    s[j] = S[POS[j]];
    int c = Xi[ct[s[j]]], q = Xi[pt[j]];
    d[0][j] = (c - q + 26) % 26; d[1][j] = (c + q) % 26;
  }
  for (int o = 0; o < 2; o++)
    for (int p = 1; p <= 26; p++) {
      int cls[NS];
      for (int j = 0; j < NS; j++) cls[j] = (o == 0 ? POS[j] : s[j]) % p;
      for (int g = 0; g < 2; g++) {
        int best[26][4]; memset(best, 0, sizeof best);
        for (int a = 0; a < NS; a++) {
          int cnt[4] = {0,0,0,0};
          for (int t = 0; t < NS; t++) if (cls[t] == cls[a]) {
            int df = (d[g][t] - d[g][a] + 26) % 26;
            if (df <= 6) { cnt[3]++; if (df <= 4) { cnt[2]++; if (df <= 2) { cnt[1]++; if (df == 0) cnt[0]++; } } }
          }
          for (int w = 0; w < 4; w++) if (cnt[w] > best[cls[a]][w]) best[cls[a]][w] = cnt[w];
        }
        for (int w = 0; w < 4; w++) { int L = 0; for (int c = 0; c < p; c++) L += best[c][w]; out[g][o][p-1][w] = L; }
      }
    }
}

void one(const int *ct, const int16_t *S, const int *Xi, const int *pt, int *out) {
  frame_loads(ct, S, Xi, pt, (int (*)[2][26][4])out);
}

/* scan all frames: mx/cnt/arg each [2][2][26][4] */
void scan(const int *ct, const int16_t *F, long n, const int *Xi, const int *pt, int *mx, long *cnt, long *arg) {
  const int M = 2*2*26*4;
  for (int k = 0; k < M; k++) { mx[k] = -1; cnt[k] = 0; arg[k] = -1; }
  #pragma omp parallel
  {
    int lmx[2*2*26*4]; long lcnt[2*2*26*4], larg[2*2*26*4]; int o[2][2][26][4];
    for (int k = 0; k < M; k++) { lmx[k] = -1; lcnt[k] = 0; larg[k] = -1; }
    #pragma omp for schedule(static)
    for (long f = 0; f < n; f++) {
      frame_loads(ct, F + f*97, Xi, pt, o);
      int *v = &o[0][0][0][0];
      for (int k = 0; k < M; k++) {
        if (v[k] > lmx[k]) { lmx[k] = v[k]; lcnt[k] = 1; larg[k] = f; }
        else if (v[k] == lmx[k]) { lcnt[k]++; if (f < larg[k]) larg[k] = f; }
      }
    }
    #pragma omp critical
    for (int k = 0; k < M; k++) {
      if (lmx[k] > mx[k]) { mx[k] = lmx[k]; cnt[k] = lcnt[k]; arg[k] = larg[k]; }
      else if (lmx[k] == mx[k]) { cnt[k] += lcnt[k]; if (larg[k] < arg[k]) arg[k] = larg[k]; }
    }
  }
}
