/* Cycle 261 (case 246, PREREG261, I-477): exact forward / FFBS / Viterbi for a sparse-key substitution under an
   order-3 (quadgram) English chain. State = last three PT letters (26^3). Library (no main): build with
   gcc -O3 -march=x86-64-v2 -fopenmp -shared -fPIC pc261.c -o pc261.so
   E[p*26+c] = emission factor at a non-clamped seat (the caller passes 26 * P(c|p), so the result is the log
   likelihood ratio against the iid-uniform null directly). clamp[i] = -1 (free) or the PT letter fixed at seat i
   (emission 1, CT not used). pi3[abc] = P(first three letters), T[abcd] = P(d | abc). */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#define S3 17576
#define L 97

static double step(const double *al, double *nx, const double *T, const double *e) {
    /* nx[bcd] = e[d] * sum_a al[abc] T[abcd]; returns sum, normalises nx */
    memset(nx, 0, sizeof(double) * S3);
    for (int a = 0; a < 26; a++)
        for (int bc = 0; bc < 676; bc++) {
            double v = al[a * 676 + bc];
            if (v == 0.0) continue;
            const double *t = T + ((size_t)(a * 676 + bc)) * 26;
            double *o = nx + bc * 26;
            for (int d = 0; d < 26; d++) o[d] += v * t[d];
        }
    double s = 0.0;
    for (int bc = 0; bc < 676; bc++) {
        double *o = nx + bc * 26;
        for (int d = 0; d < 26; d++) { o[d] *= e[d]; s += o[d]; }
    }
    double inv = 1.0 / s;
    for (int k = 0; k < S3; k++) nx[k] *= inv;
    return s;
}

static void emis_vec(int i, const int *ct, const double *E, const int *clamp, double *e) {
    if (clamp[i] >= 0) { for (int p = 0; p < 26; p++) e[p] = 0.0; e[clamp[i]] = 1.0; return; }
    if (ct == NULL) { for (int p = 0; p < 26; p++) e[p] = 1.0; return; }
    for (int p = 0; p < 26; p++) e[p] = E[p * 26 + ct[i]];
}

static double fwd_one(const int *ct, const double *E, const int *clamp, const double *pi3, const double *T,
                      double *store /* L*S3 or NULL */) {
    double *al = malloc(sizeof(double) * S3), *nx = malloc(sizeof(double) * S3);
    double e0[26], e1[26], e2[26], ll = 0.0, s = 0.0;
    emis_vec(0, ct, E, clamp, e0); emis_vec(1, ct, E, clamp, e1); emis_vec(2, ct, E, clamp, e2);
    for (int k = 0; k < S3; k++) { al[k] = pi3[k] * e0[k / 676] * e1[(k / 26) % 26] * e2[k % 26]; s += al[k]; }
    for (int k = 0; k < S3; k++) al[k] /= s;
    ll = log(s);
    if (store) memcpy(store + 2 * S3, al, sizeof(double) * S3);
    for (int i = 3; i < L; i++) {
        double e[26]; emis_vec(i, ct, E, clamp, e);
        ll += log(step(al, nx, T, e));
        double *t = al; al = nx; nx = t;
        if (store) memcpy(store + (size_t)i * S3, al, sizeof(double) * S3);
    }
    free(al); free(nx);
    return ll;
}

/* batch log-LR for n texts (n x 97 ints) */
void fwd_batch(int n, const int *cts, const double *E, const int *clamp, const double *pi3, const double *T, double *out) {
    #pragma omp parallel for schedule(dynamic, 1)
    for (int r = 0; r < n; r++) out[r] = fwd_one(cts + (size_t)r * L, E, clamp, pi3, T, NULL);
}

static uint64_t sm(uint64_t *x) {
    uint64_t z = (*x += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL; z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}
static double unif(uint64_t *x) { return (sm(x) >> 11) * (1.0 / 9007199254740992.0); }

/* forward-filter backward-sample n PT texts from the chain conditioned on the clamped seats */
void ffbs_batch(int n, const uint64_t *seeds, const int *clamp, const double *pi3, const double *T, int *out) {
    #pragma omp parallel for schedule(dynamic, 1)
    for (int r = 0; r < n; r++) {
        double *st = malloc(sizeof(double) * (size_t)L * S3);
        fwd_one(NULL, NULL, clamp, pi3, T, st);
        uint64_t x = seeds[r]; int *pt = out + (size_t)r * L;
        double u = unif(&x), c = 0.0; int k = 0;
        const double *a = st + (size_t)(L - 1) * S3;
        for (k = 0; k < S3 - 1; k++) { c += a[k]; if (c > u) break; }
        pt[L - 3] = k / 676; pt[L - 2] = (k / 26) % 26; pt[L - 1] = k % 26;
        for (int i = L - 2; i >= 2; i--) {           /* state at i = (pt[i-2], pt[i-1], pt[i]); sample pt[i-2] */
            int b = pt[i - 1], cc = pt[i], d = pt[i + 1]; double w[26], s = 0.0;
            const double *ai = st + (size_t)i * S3;
            for (int aa = 0; aa < 26; aa++) { w[aa] = ai[aa * 676 + b * 26 + cc] * T[((size_t)(aa * 676 + b * 26 + cc)) * 26 + d]; s += w[aa]; }
            u = unif(&x) * s; c = 0.0; int aa;
            for (aa = 0; aa < 25; aa++) { c += w[aa]; if (c > u) break; }
            pt[i - 2] = aa;
        }
        free(st);
    }
}

/* Viterbi (max-product, log space) for one text; out = 97 letters */
void viterbi(const int *ct, const double *E, const int *clamp, const double *pi3, const double *T, int *out) {
    double *dl = malloc(sizeof(double) * S3), *nd = malloc(sizeof(double) * S3);
    unsigned char *bp = malloc((size_t)L * S3);
    double e0[26], e1[26], e2[26];
    emis_vec(0, ct, E, clamp, e0); emis_vec(1, ct, E, clamp, e1); emis_vec(2, ct, E, clamp, e2);
    for (int k = 0; k < S3; k++) dl[k] = log(pi3[k] * e0[k / 676] * e1[(k / 26) % 26] * e2[k % 26]);
    for (int i = 3; i < L; i++) {
        double e[26]; emis_vec(i, ct, E, clamp, e);
        for (int k = 0; k < S3; k++) nd[k] = -INFINITY;
        for (int a = 0; a < 26; a++)
            for (int bc = 0; bc < 676; bc++) {
                double v = dl[a * 676 + bc]; if (v == -INFINITY) continue;
                const double *t = T + ((size_t)(a * 676 + bc)) * 26;
                for (int d = 0; d < 26; d++) {
                    double z = v + log(t[d]); int k = bc * 26 + d;
                    if (z > nd[k]) { nd[k] = z; bp[(size_t)i * S3 + k] = (unsigned char)a; }
                }
            }
        for (int k = 0; k < S3; k++) dl[k] = nd[k] + log(e[k % 26]);
    }
    int best = 0; for (int k = 1; k < S3; k++) if (dl[k] > dl[best]) best = k;
    out[L - 3] = best / 676; out[L - 2] = (best / 26) % 26; out[L - 1] = best % 26;
    for (int i = L - 1; i >= 3; i--) {
        int k = out[i - 2] * 676 + out[i - 1] * 26 + out[i];
        out[i - 3] = bp[(size_t)i * S3 + k];
    }
    free(dl); free(nd); free(bp);
}
