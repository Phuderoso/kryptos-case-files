/* Cycle 246 (I-416, PREREG246): English search over two-cube Trifid cells (case 231 Part S model, encoding of
   tools/cycle245/tri245.py).  pt[i] = alpha[cell(i)], cell digits read from the B-coordinates of carved letters:
   o0: pt = inv_trifid(ct; in A, out B);  o1: pt = trifid(ct; in B, out A);  alpha = A as cube order (cell -> symbol).
   Simulated annealing over B (letter -> cell) with alpha re-optimised after every move: alpha is forced so the crib
   letters sit on their cells (greedy letter -> cell matching by counts), then greedy best-improvement swaps of the 14
   non-crib cells.  B moves: change one axis digit of one letter, or swap one axis digit between two letters; B may pass
   through non-injective states.  Score = sum log10 quadgrams (qg.bin; a quadgram containing '#' scores HQ = -7)
   - LAM * (crib letters wrong) - MU * (colliding letters).  Only states with 0 wrong crib letters and 0 collisions
   (= a valid two-cube Trifid decrypt with both cribs 24/24) are recorded; qmean = score / 94.  Start B = SAT model
   (tri245.solve) or 'R' (random B each restart).  Defaults LAM = MU = 20, T 1.0 -> 0.05 (fixed in PREREG246).
   stdin: LABEL CT P O SEED RESTARTS ITERS BSTART(27, cube order) ; stdout: LABEL P O qmean nhash total PT A B
   build: gcc -O3 -march=native -o sa246 sa246.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static float *QG; static const int N=97;
static int SRCJ[97][3], SRCA[97][3], CRIB[97], CP[24], CL[24];
static uint64_t rs; static inline uint64_t rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline double U(void){return (rnd()>>11)*(1.0/9007199254740992.0);}
#ifndef LAM
#define LAM 20.0
#endif
#define HQ (-7.0) /* score of a quadgram containing '#' */
static void build(int p,int o){
  for(int b=0;b<N;b+=p){int L=(N-b<p)?N-b:p;
    if(o==0){ for(int i=0;i<L;i++) for(int q=0;q<3;q++){int s=q*L+i; SRCJ[b+i][q]=b+s/3; SRCA[b+i][q]=s%3;} }
    else { for(int k=0;k<L;k++) for(int q=0;q<3;q++){int s=3*k+q; SRCJ[b+k][q]=b+s%L; SRCA[b+k][q]=s/L;} } } }
static inline int cellof(const int *ct,const int *Bc,int i){int c=0; for(int q=0;q<3;q++){int x=Bc[ct[SRCJ[i][q]]],a=SRCA[i][q];
  c=c*3+(a==0? x/9 : a==1? (x/3)%3 : x%3);} return c;}
static int crib_ok(const int *ct,const int *Bc,int *lc){ /* lc[letter]=cell or -1 */
  int cl[27]; for(int i=0;i<27;i++){cl[i]=-1; lc[i]=-1;}
  for(int k=0;k<24;k++){int c=cellof(ct,Bc,CP[k]),l=CL[k]; if(cl[c]<0) cl[c]=l; else if(cl[c]!=l) return 0;
    if(lc[l]<0) lc[l]=c; else if(lc[l]!=c) return 0;} return 1; }
static void force(int *al,const int *lc){ for(int l=0;l<26;l++) if(lc[l]>=0){int c=lc[l],cur=-1; for(int x=0;x<27;x++) if(al[x]==l) cur=x;
  int t=al[c]; al[c]=l; al[cur]=t;} }
static double score(const int *ct,const int *Bc,const int *al,int *pt,double *qm,int *nh){
  for(int i=0;i<N;i++) pt[i]=al[cellof(ct,Bc,i)]; double s=0; int h=0,nq=0;
  for(int i=0;i<N;i++) if(pt[i]==26) h++;
  for(int i=0;i+3<N;i++){ nq++; if(pt[i]==26||pt[i+1]==26||pt[i+2]==26||pt[i+3]==26){ s+=HQ; continue; }
    s+=QG[((pt[i]*26+pt[i+1])*26+pt[i+2])*26+pt[i+3]]; }
  *qm=s/nq; *nh=h; return s; }
#ifndef TSTART
#define TSTART 1.0
#endif
#ifndef TEND
#define TEND 0.05
#endif
static double qsum(const int *cl,const int *al){ double s=0; for(int i=0;i+3<N;i++){int a=al[cl[i]],b=al[cl[i+1]],c=al[cl[i+2]],d=al[cl[i+3]];
  s+= (a==26||b==26||c==26||d==26)? HQ : QG[((a*26+b)*26+c)*26+d];} return s; }
static void climb(const int *ct,const int *Bc,int *al,const int *lc,int *cl){ /* greedy best-improvement over swaps of non-crib cells */
  for(int i=0;i<N;i++) cl[i]=cellof(ct,Bc,i); int fr[27],nf=0; for(int c=0;c<27;c++){int l=al[c]; if(!(l<26&&lc[l]>=0)) fr[nf++]=c;}
  double cur=qsum(cl,al); for(int pass=0;pass<20;pass++){ int imp=0;
    for(int x=0;x<nf;x++) for(int y=x+1;y<nf;y++){ int a=fr[x],b=fr[y],t=al[a];al[a]=al[b];al[b]=t; double s=qsum(cl,al);
      if(s>cur+1e-9){cur=s;imp=1;} else {t=al[a];al[a]=al[b];al[b]=t;} }
    if(!imp) break; } }
static int crib_soft(const int *ct,const int *Bc,int *lc){ /* greedy letter->cell matching by counts; returns crib letters left wrong */
  int cell[24]; for(int k=0;k<24;k++) cell[k]=cellof(ct,Bc,CP[k]); for(int i=0;i<27;i++) lc[i]=-1;
  int claimed[27]={0}; for(;;){ int bn=0,bl=-1,bc=-1;
    for(int k=0;k<24;k++){int l=CL[k],c=cell[k]; if(lc[l]>=0||claimed[c]) continue; int n=0;
      for(int m=0;m<24;m++) if(CL[m]==l&&cell[m]==c) n++; if(n>bn){bn=n;bl=l;bc=c;}}
    if(bl<0) break; lc[bl]=bc; claimed[bc]=1; }
  int w=0; for(int k=0;k<24;k++) if(lc[CL[k]]!=cell[k]) w++;
  for(int l=0;l<26;l++) if(lc[l]<0){ int isc=0; for(int k=0;k<24;k++) if(CL[k]==l) isc=1;
    if(isc) for(int c=0;c<27;c++) if(!claimed[c]){lc[l]=c;claimed[c]=1;break;} }
  return w; }
static int collisions(int *Bc){ int seen[27]={0},c=0; for(int s=0;s<26;s++){ if(seen[Bc[s]]) c++; seen[Bc[s]]=1; }
  if(!c){ for(int t=0;t<27;t++) if(!seen[t]) Bc[26]=t; } return c; } /* '#' takes the free cell when the 26 letters are distinct */
#ifndef MU
#define MU 20.0
#endif
static int sym(char ch){return ch=='#'?26:ch-'A';}
int main(void){
  FILE*f=fopen("qg.bin","rb"); QG=malloc(4*456976); if(!f||fread(QG,4,456976,f)!=456976) return 1; fclose(f);
  const char*cr1="EASTNORTHEAST",*cr2="BERLINCLOCK"; for(int i=0;i<N;i++) CRIB[i]=-1;
  for(int i=0;i<13;i++) CRIB[21+i]=cr1[i]-'A'; for(int i=0;i<11;i++) CRIB[63+i]=cr2[i]-'A';
  {int k=0; for(int i=0;i<N;i++) if(CRIB[i]>=0){CP[k]=i;CL[k]=CRIB[i];k++;}}
  char lab[64], cts[256], bs[64]; int p,o,R; long long IT; unsigned long long seed;
  while(scanf("%63s %255s %d %d %llu %d %lld %63s",lab,cts,&p,&o,&seed,&R,&IT,bs)==8){
    int ct[97]; for(int i=0;i<N;i++) ct[i]=cts[i]-'A'; build(p,o); rs=seed*0x9E3779B97F4A7C15ULL+12345;
    if(!(bs[0]=='R' && bs[1]==0) && strlen(bs)!=27){ printf("%s %d %d SKIPPED_%s\n",lab,p,o,bs); fflush(stdout); continue; } /* UNSAT cell (fix, see case 232) */
    int B0[27], RANDSTART=(bs[0]=='R' && bs[1]==0); int lc[27];   /* BSTART 'R' = fresh random B every restart */
    if(!RANDSTART){ for(int t=0;t<27;t++) B0[sym(bs[t])]=t;   /* Bc[symbol]=cell */
      if(!crib_ok(ct,B0,lc)){ printf("%s %d %d START_INCONSISTENT\n",lab,p,o); fflush(stdout); continue; } }
    double bq=-99,btot=-1e18; int bpt[97],bB[27],bA[27],bh=0;
    for(int r=0;r<R;r++){
      int Bc[27],al[27],pt[97],cl[97]; if(RANDSTART){ for(int i=0;i<27;i++) B0[i]=i; for(int i=26;i>0;i--){int j=rnd()%(i+1),t=B0[i];B0[i]=B0[j];B0[j]=t;} }
      memcpy(Bc,B0,sizeof Bc); for(int i=0;i<27;i++) al[i]=i;
      for(int i=26;i>0;i--){int j=rnd()%(i+1),t=al[i];al[i]=al[j];al[j]=t;}
      int w0=crib_soft(ct,Bc,lc); force(al,lc); double qm; int nh; climb(ct,Bc,al,lc,cl); double cur=score(ct,Bc,al,pt,&qm,&nh)-LAM*w0;
      if(w0==0 && cur>btot){btot=cur;bq=qm;bh=nh;memcpy(bpt,pt,sizeof bpt);memcpy(bB,Bc,sizeof bB);memcpy(bA,al,sizeof bA);}
      double T0=TSTART,T1=TEND;
      for(long long t=0;t<IT;t++){ double T=T0*pow(T1/T0,(double)t/IT);
        int nB[27],nA[27],l2[27]; memcpy(nB,Bc,sizeof nB); memcpy(nA,al,sizeof nA);
        { int P3[3]={9,3,1}; int a=rnd()%26, ax=rnd()%3, da=(nB[a]/P3[ax])%3;
          if(rnd()&1){ int b=rnd()%26; int db=(nB[b]/P3[ax])%3; if(a==b||da==db) continue; nB[a]+=(db-da)*P3[ax]; nB[b]+=(da-db)*P3[ax]; }
          else { int v=(da+1+rnd()%2)%3; nB[a]+=(v-da)*P3[ax]; } }
        int col2=collisions(nB);
        int w2=crib_soft(ct,nB,l2); force(nA,l2); climb(ct,nB,nA,l2,cl);
        double q2; int h2; int p2[97]; double s2=score(ct,nB,nA,p2,&q2,&h2)-LAM*w2-MU*col2;
        if(s2>=cur || U()<exp((s2-cur)/T)){ cur=s2; memcpy(Bc,nB,sizeof Bc); memcpy(al,nA,sizeof al); memcpy(lc,l2,sizeof lc);
          if(w2==0 && col2==0 && s2>btot){btot=s2;bq=q2;bh=h2;memcpy(bpt,p2,sizeof bpt);memcpy(bB,Bc,sizeof bB);memcpy(bA,al,sizeof bA);} } } }
    if(btot<-1e17){ printf("%s %d %d NONE\n",lab,p,o); fflush(stdout); continue; }
    char P[98],A[28],B[28]; for(int i=0;i<N;i++) P[i]= bpt[i]==26?'#':'A'+bpt[i]; P[97]=0;
    for(int c=0;c<27;c++) A[c]= bA[c]==26?'#':'A'+bA[c]; A[27]=0; for(int s=0;s<27;s++) B[bB[s]]= s==26?'#':'A'+s; B[27]=0;
    printf("%s %d %d %.5f %d %.3f %s %s %s\n",lab,p,o,bq,bh,btot,P,A,B); fflush(stdout); }
  return 0; }
