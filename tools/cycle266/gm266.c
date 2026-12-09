/* Cycle 266 (case 251, I-527): Gromark (base 10, lagged-Fibonacci digits d[i] = d[i-L] + d[i-L+1] mod 10) with BOTH
   alphabets arbitrary, direct or behind a transposition.
   Model: plaintext index i, carved position S[i] (repo convention). D_i = C[S[i]]. Key index g(i) = i (ix 0: Gromark on the
   plaintext index, then transpose) or S[i] (ix 1: transpose first, Gromark on the carved index).
   Cipher: y(D_i) = x(p_i) + d[g(i)] (mod 26); x = plain-alphabet index (PA^-1), y = cipher-alphabet index (CA^-1), both
   arbitrary permutations. Beaufort / variant are the same model with x or y reflected.
   Feasibility (census): per frame the 24 crib edges (x-node p_t, y-node D_t) form a graph that does not depend on the primer;
   a spanning forest turns every non-tree edge into a cycle constraint (signed sum of slot digits == 0 mod 26) and every pair of
   same-side nodes in one component into an injectivity constraint (signed sum != 0 mod 26). A primer is feasible iff all hold.
   One-error (onee): feasible after dropping some single crib slot (equivalent to one wrong crib or carved letter at that slot).
   usage:
     gm266 census CT PERMS|- label ix Lmin Lmax qlo qhi onee(0/1) list(0/1/2)   (list 1: F lines strict; 2: also E lines one-error)
     gm266 sa CT PERMS|- qg.bin restarts iters seed  < configs ("id q ix L primer")       -> "S id q ix L primer best text" */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>
#define N 97
static int C[N]; static int CI[24], CP[24];
static const char *CR="EASTNORTHEASTBERLINCLOCK";
typedef struct { int n; signed char s[24]; unsigned char t[24]; } Lin;   /* sum s_j * d[g(t_j)] */
typedef struct { int ncyc, ninj; Lin cyc[24]; Lin inj[400]; } Cons;
/* build constraints for a frame using only slots with mask bit set */
static void build(const int *D, unsigned mask, Cons *K){
  int adj[52][24], na[52]; memset(na,0,sizeof na);
  for(int t=0;t<24;t++) if(mask>>t&1){ int u=CP[t], v=26+D[t]; adj[u][na[u]++]=t; adj[v][na[v]++]=t; }
  int comp[52]; Lin pot[52]; int seen[52]; for(int v=0;v<52;v++){seen[v]=0;comp[v]=-1;}
  int tree[24]={0}; int nc=0; K->ncyc=0; K->ninj=0;
  for(int r=0;r<52;r++){ if(!na[r]||seen[r]) continue; int st[52],sp=0; st[sp++]=r; seen[r]=1; comp[r]=nc; pot[r].n=0;
    while(sp){ int u=st[--sp]; for(int a=0;a<na[u];a++){ int t=adj[u][a]; int pu=CP[t], pv=26+D[t]; int w=(u==pu)?pv:pu;
        if(seen[w]) continue; seen[w]=1; comp[w]=nc; tree[t]=1; pot[w]=pot[u];
        /* val(pv) - val(pu) = d_t ; going pu->pv adds +d_t, pv->pu adds -d_t */
        int sg=(u==pu)?1:-1; int f=-1; for(int j=0;j<pot[w].n;j++) if(pot[w].t[j]==t) f=j;
        if(f>=0){ pot[w].s[f]+=sg; } else { pot[w].t[pot[w].n]=t; pot[w].s[pot[w].n]=sg; pot[w].n++; }
        st[sp++]=w; } }
    nc++; }
  /* cycle constraints: pot(pv) - pot(pu) - d_t == 0 */
  for(int t=0;t<24;t++) if((mask>>t&1) && !tree[t]){ int pu=CP[t], pv=26+D[t]; int co[24]={0};
      for(int j=0;j<pot[pv].n;j++) co[pot[pv].t[j]]+=pot[pv].s[j]; for(int j=0;j<pot[pu].n;j++) co[pot[pu].t[j]]-=pot[pu].s[j]; co[t]-=1;
      Lin *L=&K->cyc[K->ncyc]; L->n=0; for(int j=0;j<24;j++) if(co[j]){L->t[L->n]=j;L->s[L->n]=co[j];L->n++;}
      if(L->n) K->ncyc++; else {} }
  for(int a=0;a<52;a++) for(int b=a+1;b<52;b++){ if(!na[a]||!na[b]||(a>=26)!=(b>=26)||comp[a]!=comp[b]) continue;
      int co[24]={0}; for(int j=0;j<pot[a].n;j++) co[pot[a].t[j]]+=pot[a].s[j]; for(int j=0;j<pot[b].n;j++) co[pot[b].t[j]]-=pot[b].s[j];
      Lin *L=&K->inj[K->ninj]; L->n=0; for(int j=0;j<24;j++) if(co[j]){L->t[L->n]=j;L->s[L->n]=co[j];L->n++;}
      K->ninj++; }
}
static inline int evalc(const Cons *K, const int *kv){ /* kv[t] = digit at slot t */
  for(int c=0;c<K->ncyc;c++){ const Lin *L=&K->cyc[c]; int s=0; for(int j=0;j<L->n;j++) s+=L->s[j]*kv[L->t[j]]; if(((s%26)+26)%26) return 0; }
  for(int c=0;c<K->ninj;c++){ const Lin *L=&K->inj[c]; int s=0; for(int j=0;j<L->n;j++) s+=L->s[j]*kv[L->t[j]]; if(!(((s%26)+26)%26)) return 0; }
  return 1; }
static void keygen(long p,int L,int *k){ for(int i=L-1;i>=0;i--){k[i]=p%10;p/=10;} for(int i=L;i<N;i++) k[i]=(k[i-L]+k[i-L+1])%10; }
static short *loadperms(const char *fn,long *np){ if(!strcmp(fn,"-")){ short *P=malloc(2*N); for(int i=0;i<N;i++)P[i]=i; *np=1; return P; }
  FILE*f=fopen(fn,"rb"); fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET); *np=sz/(2*N); short*P=malloc(sz);
  if(fread(P,2,*np*N,f)!=(size_t)(*np*N)) exit(3); fclose(f); return P; }
/* ---------------- annealing ---------------- */
static float *QG;
static uint64_t rs; static inline uint32_t rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (uint32_t)(rs>>11); }
static inline double frand(void){ return (rnd()&0xffffff)/16777216.0; }
static double score(const int *D,const int *kg,const int *x,const int *y,int *P){ int xi[26]; for(int a=0;a<26;a++) xi[x[a]]=a;
  for(int i=0;i<N;i++){ int v=y[D[i]]-kg[i]; if(v<0)v+=26; P[i]=xi[v]; }
  double s=0; for(int i=0;i+3<N;i++) s+=QG[((P[i]*26+P[i+1])*26+P[i+2])*26+P[i+3]]; return s/(N-3); }
static double anneal(const int *D,const int *kg,int restarts,long iters,int *best){
  /* components with actual digits */
  int par[52],pot[52]; for(int v=0;v<52;v++){par[v]=v;pot[v]=0;}
  #define FIND(v0,R) { int v_=v0, acc_=0; while(par[v_]!=v_){acc_+=pot[v_]; v_=par[v_];} R=v_; potv=acc_%26; }
  int used[52]={0};
  for(int t=0;t<24;t++){ int a=CP[t], b=26+D[CI[t]]; used[a]=used[b]=1; int ra,rb,pa_,pb_,potv; FIND(a,ra); pa_=potv; FIND(b,rb); pb_=potv;
    int w=kg[CI[t]]; if(ra==rb){ if(((pb_-pa_-w)%26+26)%26) return -99; } else { par[rb]=ra; pot[rb]=((pa_+w-pb_)%26+26)%26; } }
  int comp[52],pv[52],nc=0,rid[52]; for(int v=0;v<52;v++) rid[v]=-1;
  for(int v=0;v<52;v++){ if(!used[v]){comp[v]=-1;continue;} int r,potv; FIND(v,r); if(rid[r]<0) rid[r]=nc++; comp[v]=rid[r]; pv[v]=potv; }
  int cm[64][52], ncm[64]; memset(ncm,0,sizeof ncm); for(int v=0;v<52;v++) if(comp[v]>=0) cm[comp[v]][ncm[comp[v]]++]=v;
  double gb=-1e9; int P[N];
  for(int r=0;r<restarts;r++){
    int val[52], ok=0;
    for(int tries=0;tries<10000&&!ok;tries++){ int occ[2][26]; memset(occ,0,sizeof occ); ok=1;
      for(int c=0;c<nc&&ok;c++){ int got=0; for(int t2=0;t2<300&&!got;t2++){ int o=rnd()%26,clash=0;
          for(int j=0;j<ncm[c];j++){int v=cm[c][j]; if(occ[v>=26][(o+pv[v])%26]){clash=1;break;}}
          if(!clash){ for(int j=0;j<ncm[c];j++){int v=cm[c][j]; val[v]=(o+pv[v])%26; occ[v>=26][val[v]]=1;} got=1; } }
        if(!got) ok=0; }
      if(ok) for(int s=0;s<2;s++){ int fr[26],nf=0; for(int a=0;a<26;a++) if(!occ[s][a]) fr[nf++]=a;
          for(int a=nf-1;a>0;a--){int b=rnd()%(a+1),t=fr[a];fr[a]=fr[b];fr[b]=t;}
          int z=0; for(int a=0;a<26;a++){int v=s*26+a; if(comp[v]<0) val[v]=fr[z++];} } }
    if(!ok) return -98;
    int x[26],y[26]; for(int a=0;a<26;a++){x[a]=val[a];y[a]=val[26+a];}
    double cur=score(D,kg,x,y,P);
    for(int t=0;t<24;t++) if(P[CI[t]]!=CP[t]){ fprintf(stderr,"BUG crib\n"); exit(5); }
    if(cur>gb){gb=cur;memcpy(best,P,sizeof P);}
    for(long it=0;it<iters;it++){ double T=0.04*(1.0-(double)it/iters)+0.001;
      int sx[26],sy[26]; memcpy(sx,x,sizeof x); memcpy(sy,y,sizeof y);
      if(rnd()%3){ int s=rnd()&1,a=rnd()%26,b=rnd()%26; if(a==b||comp[s*26+a]>=0||comp[s*26+b]>=0) continue; int*A=s?y:x; int t=A[a];A[a]=A[b];A[b]=t; }
      else { if(!nc) continue; int c=rnd()%nc,d=1+rnd()%25,bad=0;
        for(int s=0;s<2&&!bad;s++){ int*A=s?y:x; int holder[26]; for(int a=0;a<26;a++) holder[A[a]]=a;
          int oldv[26],nwv[26],no=0,inc[26]={0},inn[26]={0};
          for(int a=0;a<26;a++) if(comp[s*26+a]==c){oldv[no]=A[a];nwv[no]=(A[a]+d)%26;inc[oldv[no]]=1;no++;}
          for(int i=0;i<no;i++) inn[nwv[i]]=1;
          int vac[26],nv=0,disp[26],nd=0; for(int i=0;i<no;i++){ if(!inn[oldv[i]]) vac[nv++]=oldv[i]; if(!inc[nwv[i]]){int h=holder[nwv[i]]; if(comp[s*26+h]>=0){bad=1;break;} disp[nd++]=h;} }
          if(bad) break;
          for(int a=0;a<26;a++) if(comp[s*26+a]==c) A[a]=(A[a]+d)%26;
          for(int i=0;i<nd;i++) A[disp[i]]=vac[i]; }
        if(bad){ memcpy(x,sx,sizeof x); memcpy(y,sy,sizeof y); continue; } }
      int Q[N]; double s2=score(D,kg,x,y,Q);
      if(s2>=cur||frand()<exp((s2-cur)/T)){ cur=s2; if(s2>gb){gb=s2;memcpy(best,Q,sizeof Q);} }
      else { memcpy(x,sx,sizeof x); memcpy(y,sy,sizeof y); } }
    /* crib check on best */
  }
  for(int t=0;t<24;t++) if(best[CI[t]]!=CP[t]){ fprintf(stderr,"BUG crib best\n"); exit(5); }
  return gb; }
int main(int argc,char**argv){
  const char *ct=argv[2]; if((int)strlen(ct)!=N){fprintf(stderr,"len\n");return 1;} for(int i=0;i<N;i++) C[i]=ct[i]-'A';
  for(int t=0;t<24;t++){ CI[t]= t<13? 21+t : 63+(t-13); CP[t]=CR[t]-'A'; }
  long np; short *PP=loadperms(argv[3],&np);
  if(!strcmp(argv[1],"census")){
    const char*lab=argv[4]; int ix=atoi(argv[5]),Lmin=atoi(argv[6]),Lmax=atoi(argv[7]); long qlo=atol(argv[8]),qhi=atol(argv[9]); int onee=atoi(argv[10]),lst=atoi(argv[11]); long stride=argc>12?atol(argv[12]):1;
    if(qhi>np) qhi=np;
    for(int L=Lmin;L<=Lmax;L++){ long lim=1; for(int i=0;i<L;i++) lim*=10;
      /* digits per primer at all 97 indices (compact) */
      int single=(np==1 || qhi-qlo==1); unsigned char *KD=NULL;
      if(!single){ KD=malloc(lim*N);
        #pragma omp parallel for schedule(static)
        for(long p=0;p<lim;p++){ int k[N]; keygen(p,L,k); for(int i=0;i<N;i++) KD[p*N+i]=k[i]; } }
      long tot_s=0,tot_e=0,fr_s=0,fr_e=0;
      if(single){ /* parallel over primers */
        long q=qlo; const short*S=PP+q*N; int D[24],g[24]; for(int t=0;t<24;t++){D[t]=C[S[CI[t]]]; g[t]= ix? S[CI[t]] : CI[t];}
        Cons K0; build(D,0xFFFFFF,&K0); Cons *KE=malloc(24*sizeof(Cons)); if(onee) for(int t=0;t<24;t++) build(D,0xFFFFFF&~(1u<<t),&KE[t]);
        #pragma omp parallel for schedule(dynamic,4096) reduction(+:tot_s,tot_e)
        for(long p=0;p<lim;p++){ int kv[24],k[N]; keygen(p,L,k); for(int t=0;t<24;t++) kv[t]=k[g[t]];
          int fs=evalc(&K0,kv), fe=fs; if(!fs&&onee) for(int t=0;t<24&&!fe;t++) fe=evalc(&KE[t],kv);
          tot_s+=fs; tot_e+=fe;
          if((fs&&lst)||(fe&&lst==2)){
            #pragma omp critical
            printf("%c %s %d %d %ld %0*ld\n",fs?'F':'E',lab,ix,L,q,L,p); } }
        fr_s=tot_s>0; fr_e=tot_e>0; free(KE);
      } else {
        #pragma omp parallel for schedule(dynamic,64) reduction(+:tot_s,tot_e,fr_s,fr_e)
        for(long q=qlo;q<qhi;q++){ if((q-qlo)%stride) continue; const short*S=PP+q*N; int D[24],g[24]; for(int t=0;t<24;t++){D[t]=C[S[CI[t]]]; g[t]= ix? S[CI[t]] : CI[t];}
          Cons K0; build(D,0xFFFFFF,&K0); Cons *KE=NULL; if(onee){ KE=malloc(24*sizeof(Cons)); for(int t=0;t<24;t++) build(D,0xFFFFFF&~(1u<<t),&KE[t]); }
          long cs=0,ce=0;
          for(long p=0;p<lim;p++){ int kv[24]; for(int t=0;t<24;t++) kv[t]=KD[p*N+g[t]];
            int fs=evalc(&K0,kv), fe=fs; if(!fs&&onee) for(int t=0;t<24&&!fe;t++) fe=evalc(&KE[t],kv);
            cs+=fs; ce+=fe;
            if((fs&&lst)||(fe&&lst==2)){
              #pragma omp critical
              printf("%c %s %d %d %ld %0*ld\n",fs?'F':'E',lab,ix,L,q,L,p); } }
          tot_s+=cs; tot_e+=ce; fr_s+=cs>0; fr_e+=ce>0; free(KE); }
      }
      printf("H %s ix%d L%d frames %ld stride %ld primers %ld strict %ld onee %ld frames_strict %ld frames_onee %ld\n",lab,ix,L,(qhi-qlo+stride-1)/stride,stride,lim,tot_s,onee?tot_e:-1,fr_s,onee?fr_e:-1);
      fflush(stdout); free(KD); }
    printf("END %s\n",lab); return 0; }
  if(!strcmp(argv[1],"sa")){
    QG=malloc(4*456976); FILE*f=fopen(argv[4],"rb"); if(fread(QG,4,456976,f)!=456976) return 1; fclose(f);
    int R=atoi(argv[5]); long it=atol(argv[6]); long seed=atol(argv[7]);
    char id[64]; long q; int ix,L; char prs[32];
    while(scanf("%63s %ld %d %d %31s",id,&q,&ix,&L,prs)==5){
      const short*S=PP+q*N; int D[N],kg[N],k[N]; keygen(atol(prs),L,k);
      for(int i=0;i<N;i++){ D[i]=C[S[i]]; kg[i]=k[ix?S[i]:i]; }
      uint64_t h=1469598103934665603ULL; for(char*c=id;*c;c++){h^=(unsigned char)*c;h*=1099511628211ULL;} for(char*c=prs;*c;c++){h^=(unsigned char)*c;h*=1099511628211ULL;}
      rs=h^((uint64_t)seed*0x9E3779B97F4A7C15ULL)^((uint64_t)q<<20)^(uint64_t)ix; if(!rs) rs=1; for(int w=0;w<10;w++) rnd();
      int best[N]; double b=anneal(D,kg,R,it,best);
      printf("S %s %ld %d %d %s %.4f ",id,q,ix,L,prs,b); if(b>-90) for(int i=0;i<N;i++) putchar('A'+best[i]); printf("\n"); fflush(stdout); }
    return 0; }
  return 1; }
