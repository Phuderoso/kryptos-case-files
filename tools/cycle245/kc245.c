/* Cycle 245 (PREREG245 Part K): Trifid with keyword cubes A (fractionation, crib side) and B (recombination, carved side).
   Cube = alphabet (26 letters, 0..25) + '#' (26) at end (E, placement 0) or front (F, placement 1); cell t = 9*layer+3*row+col.
   o0: carved = Trifid(pt; in A, out B).  o1: pt = Trifid(carved; in B, out A).
   Strict test: every equality between a crib-letter digit (cube A) and a carved-letter digit (cube B) must hold.
   usage: kc245 Alist.bin Blist.bin CT cells   (cells: "all" or a comma list p:o,p:o,...)  -> prints hits and a T line */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static const char *CRIBS[2] = {"EASTNORTHEAST", "BERLINCLOCK"};
static const int CRIBAT[2] = {21, 63};
typedef struct { uint8_t as, ad, bs, bd; } Eq;
static uint8_t *load(const char *f, long *n) {
  FILE *fp = fopen(f, "rb"); if (!fp) { perror(f); exit(1); }
  fseek(fp, 0, SEEK_END); long sz = ftell(fp); fseek(fp, 0, SEEK_SET);
  uint8_t *b = malloc(sz); if (fread(b, 1, sz, fp) != (size_t)sz) exit(2); fclose(fp); *n = sz / 26; return b; }
/* coord[list][placement][sym][3] */
static void coords(const uint8_t *alpha, int place, uint8_t c[27][3]) {
  int cell[27];
  for (int i = 0; i < 26; i++) cell[alpha[i]] = place == 0 ? i : i + 1;
  cell[26] = place == 0 ? 26 : 0;
  for (int s = 0; s < 27; s++) { c[s][0] = cell[s] / 9; c[s][1] = (cell[s] / 3) % 3; c[s][2] = cell[s] % 3; } }
int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage\n"); return 1; }
  long nA, nB; uint8_t *LA = load(argv[1], &nA), *LB = load(argv[2], &nB);
  const char *ct = argv[3]; int n = strlen(ct);
  int crib[97]; for (int i = 0; i < 97; i++) crib[i] = -1;
  for (int c = 0; c < 2; c++) for (int i = 0; CRIBS[c][i]; i++) crib[CRIBAT[c] + i] = CRIBS[c][i] - 'A';
  int cellp[194], cello[194], nc = 0;
  if (!strcmp(argv[4], "all")) { for (int p = 1; p <= 97; p++) for (int o = 0; o < 2; o++) { cellp[nc] = p; cello[nc++] = o; } }
  else { char *s = strdup(argv[4]); for (char *t = strtok(s, ","); t; t = strtok(NULL, ",")) { int p, o; sscanf(t, "%d:%d", &p, &o); cellp[nc] = p; cello[nc++] = o; } }
  static Eq E[194][300]; int ne[194];
  for (int c = 0; c < nc; c++) {
    int p = cellp[c], o = cello[c]; ne[c] = 0;
    for (int b = 0; b < n; b += p) { int L = (p < n - b) ? p : n - b;
      for (int k = 0; k < L; k++) for (int q = 0; q < 3; q++) { int j = 3 * k + q, ax = j / L, pi = j % L;
        if (o == 0) { if (crib[b + pi] >= 0) { Eq e = { crib[b + pi], ax, ct[b + k] - 'A', q }; E[c][ne[c]++] = e; } }
        else { if (crib[b + k] >= 0) { Eq e = { crib[b + k], q, ct[b + pi] - 'A', ax }; E[c][ne[c]++] = e; } } } } }
  uint8_t (*CA)[2][27][3] = malloc(sizeof(*CA) * nA), (*CB)[2][27][3] = malloc(sizeof(*CB) * nB);
  for (long i = 0; i < nA; i++) for (int pl = 0; pl < 2; pl++) coords(LA + 26 * i, pl, CA[i][pl]);
  for (long i = 0; i < nB; i++) for (int pl = 0; pl < 2; pl++) coords(LB + 26 * i, pl, CB[i][pl]);
  /* bucket B by the digits it would need at the first 3 equalities of each cell (exact; speeds the inner loop) */
  long *ord = malloc(sizeof(long) * (size_t)nc * 2 * nB); long (*off)[2][28] = malloc(sizeof(*off) * nc);
  for (int c = 0; c < nc; c++) for (int pb = 0; pb < 2; pb++) {
    long *o = ord + ((size_t)c * 2 + pb) * nB; long cnt[28] = {0}; int m = ne[c] < 3 ? ne[c] : 3;
    int *key = malloc(sizeof(int) * nB);
    for (long b = 0; b < nB; b++) { int k = 0; for (int i = 0; i < m; i++) k = 3 * k + CB[b][pb][E[c][i].bs][E[c][i].bd]; key[b] = k; cnt[k + 1]++; }
    for (int k = 0; k < 27; k++) cnt[k + 1] += cnt[k];
    for (int k = 0; k < 28; k++) off[c][pb][k] = cnt[k];
    long pos[28]; memcpy(pos, cnt, sizeof(pos));
    for (long b = 0; b < nB; b++) o[pos[key[b]]++] = b;
    free(key); }
  long long hits = 0, checks = 0;
  #pragma omp parallel for schedule(dynamic, 64) reduction(+:hits, checks)
  for (long a = 0; a < nA; a++) {
    for (int pa = 0; pa < 2; pa++) for (int c = 0; c < nc; c++) {
      int m = ne[c]; const Eq *e = E[c]; const uint8_t (*ca)[3] = CA[a][pa]; int m3 = m < 3 ? m : 3, k = 0;
      for (int i = 0; i < m3; i++) k = 3 * k + ca[e[i].as][e[i].ad];
      for (int pb = 0; pb < 2; pb++) { const long *o = ord + ((size_t)c * 2 + pb) * nB;
        for (long j = off[c][pb][k]; j < off[c][pb][k + 1]; j++) { long bb = o[j];
        const uint8_t (*cb)[3] = CB[bb][pb]; int i = 0;
        while (i < m && cb[e[i].bs][e[i].bd] == ca[e[i].as][e[i].ad]) i++;
        checks++;
        if (i == m) { hits++;
          #pragma omp critical
          printf("H A %ld %c B %ld %c p %d o %d eqs %d\n", a, "EF"[pa], bb, "EF"[pb], cellp[c], cello[c], m); } } } } }
  printf("T cells %d pairs %lld hits %lld\n", nc, checks, hits);
  return 0; }
