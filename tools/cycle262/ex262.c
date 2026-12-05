/* Cycle 262 (case 247, PREREG262): exact distribution of the case 238 statistic T1 under case 240's cipher strata
   for a FIXED period P and FIXED alphabet X, by dynamic programming over key residue classes (I-489 / Voynich C149).
   Independent re-implementation of T1 (fp253.py F1): offsets d=(CT-PT) mod 26 in -13..12 at the 24 crib seats; per w in 0..3
   and per crib letter the count of seats with |d|<=w; T1 = max over w and exact seat weight n>=5 of -log10 BinomTail(h*,n,(2w+1)/26),
   h* = max small count over letter sets of total weight n (0/1 knapsack; equals the max over the 8,068 sets with n_S>=5).
   State = 13 letters x 4 windows x 2-bit counts (104 bits). Weights = exact integer key counts (26^P <= 1.4e14).
   Modes:  ex262 exact FORM P X0..X25 TK     exact P(T1>=TK), P(load_w2>=11), P(T1>=TK | load>=11), quantiles
           ex262 brute FORM P X0..X25 TK     direct enumeration over all 26^P keys (gate for small P)
           ex262 score FORM P X0..X25        then lines of P key letters on stdin -> "T1 load" per line (recount gate)
   FORM: vig beau q3 q1 q2 (as tools/cycle255/cn255.py encrypt()). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static const char* CRIB="EASTNORTHEASTBERLINCLOCK";
static int POS[24], PTL[24], LET[24], NL[13], NLET=0; static double LT[4][25][26];
static int X[26], XI[26]; static char FORM[8];
static void init(void){
  for(int i=0;i<13;i++)POS[i]=21+i; for(int i=0;i<11;i++)POS[13+i]=63+i;
  int seen[26]={0}, map[26]; for(int i=0;i<24;i++){PTL[i]=CRIB[i]-'A'; seen[PTL[i]]=1;}
  for(int c=0;c<26;c++) if(seen[c]) map[c]=NLET++;
  for(int i=0;i<24;i++){LET[i]=map[PTL[i]]; NL[LET[i]]++;}
  for(int w=0;w<4;w++){ long double p=(2.0L*w+1)/26.0L;
    for(int n=0;n<25;n++) for(int h=0;h<=n;h++){ long double s=0; for(int k=h;k<=n;k++){ long double c=1; for(int j=0;j<k;j++) c=c*(n-j)/(j+1); s+=c*powl(p,k)*powl(1-p,n-k);} LT[w][n][h]=(double)(-log10l(s)); } }
}
static int enc(int a,int k){
  if(!strcmp(FORM,"vig")) return (a+k)%26; if(!strcmp(FORM,"beau")) return ((k-a)%26+26)%26;
  if(!strcmp(FORM,"q3")) return X[(XI[a]+k)%26]; if(!strcmp(FORM,"q1")) return (XI[a]+k)%26; if(!strcmp(FORM,"q2")) return X[(a+k)%26];
  fprintf(stderr,"bad form\n"); exit(2);
}
static int capd(int s,int k){ int c=enc(PTL[s],k); int d=((c-PTL[s])%26+26)%26; if(d>=13)d-=26; d=abs(d); return d>4?4:d; }
static inline int field(u128 st,int l,int w){ return (int)((st>>(2*(4*l+w)))&3); }
static void t1load(u128 st,double*T,int*load){
  *T=-1e300; *load=0; for(int l=0;l<NLET;l++) *load+=field(st,l,2);
  for(int w=0;w<4;w++){ int dp[25]; for(int n=0;n<25;n++)dp[n]=-1; dp[0]=0;
    for(int l=0;l<NLET;l++){ int wt=NL[l], v=field(st,l,w); for(int n=24;n>=wt;n--) if(dp[n-wt]>=0 && dp[n-wt]+v>dp[n]) dp[n]=dp[n-wt]+v; }
    for(int n=5;n<25;n++) if(dp[n]>=0){ double t=LT[w][n][dp[n]]; if(t>*T)*T=t; } }
}
static u128 delta(int s,int k){ int a=capd(s,k); u128 d=0; if(a<4) for(int w=a;w<4;w++) d+=((u128)1)<<(2*(4*LET[s]+w)); return d; }
typedef struct { u128 s; u64 c; } E;
static int cmpE(const void*a,const void*b){ u128 x=((const E*)a)->s, y=((const E*)b)->s; return x<y?-1:(x>y); }
typedef struct { double t; u64 c; } D;
static int cmpD(const void*a,const void*b){ double x=((const D*)a)->t, y=((const D*)b)->t; return x<y?-1:(x>y); }
int main(int argc,char**argv){
  init(); const char* mode=argv[1]; strncpy(FORM,argv[2],7); int P=atoi(argv[3]);
  for(int i=0;i<26;i++){X[i]=atoi(argv[4+i]); XI[X[i]]=i;}
  if(!strcmp(mode,"score")){ /* stdin lines: P X0..X25 K0..K(P-1); FORM fixed by argv; argv P and X ignored */
    int K[32]; char line[1024];
    while(fgets(line,sizeof line,stdin)){ char*q=line; int PP=(int)strtol(q,&q,10); for(int i=0;i<26;i++){X[i]=(int)strtol(q,&q,10); XI[X[i]]=i;}
      for(int i=0;i<PP;i++) K[i]=(int)strtol(q,&q,10);
      u128 st=0; for(int s=0;s<24;s++) st+=delta(s,K[POS[s]%PP]); double T;int L; t1load(st,&T,&L); printf("%.9f %d\n",T,L);} return 0; }
  double TK=atof(argv[30]);
  if(!strcmp(mode,"brute")){ u64 tot=1; for(int i=0;i<P;i++)tot*=26; u64 ge=0,l11=0,gel11=0;
    static u128 DL[24][26]; for(int s=0;s<24;s++) for(int k=0;k<26;k++) DL[s][k]=delta(s,k);
    #pragma omp parallel for reduction(+:ge,l11,gel11) schedule(static)
    for(u64 c=0;c<tot;c++){ int K[32]; u64 x=c; for(int i=0;i<P;i++){K[i]=x%26;x/=26;} u128 st=0; for(int s=0;s<24;s++) st+=DL[s][K[POS[s]%P]]; double T;int L; t1load(st,&T,&L);
      int g=T>=TK-1e-9; ge+=g; if(L>=11){l11++; gel11+=g;} }
    printf("brute %s p %d total %llu ge %llu l11 %llu gel11 %llu P_ge %.10f P_l11 %.10f P_ge_given_l11 %.10f\n",FORM,P,tot,ge,l11,gel11,(double)ge/tot,(double)l11/tot,l11?(double)gel11/l11:-1.0); return 0; }
  size_t n=1, cap=1; E* cur=malloc(sizeof(E)); cur[0].s=0; cur[0].c=1; size_t maxst=1;
  for(int r=0;r<P;r++){
    u128 cd[26]; u64 cm[26]; int nc=0;
    for(int k=0;k<26;k++){ u128 d=0; for(int s=0;s<24;s++) if(POS[s]%P==r) d+=delta(s,k);
      int f=-1; for(int j=0;j<nc;j++) if(cd[j]==d){f=j;break;} if(f<0){cd[nc]=d;cm[nc]=1;nc++;} else cm[f]++; }
    size_t m=n*nc; E* nx=malloc(m*sizeof(E)); size_t t=0;
    for(size_t a=0;a<n;a++) for(int b=0;b<nc;b++){ nx[t].s=cur[a].s+cd[b]; nx[t].c=cur[a].c*cm[b]; t++; }
    qsort(nx,m,sizeof(E),cmpE); free(cur);
    size_t o=0; for(size_t i=0;i<m;i++){ if(o>0 && nx[o-1].s==nx[i].s) nx[o-1].c+=nx[i].c; else nx[o++]=nx[i]; }
    cur=nx; n=o; if(n>maxst)maxst=n; (void)cap;
  }
  u64 tot=0,ge=0,l11=0,gel11=0; D* dist=malloc(n*sizeof(D));
  for(size_t i=0;i<n;i++){ double T;int L; t1load(cur[i].s,&T,&L); tot+=cur[i].c; if(T>=TK-1e-9)ge+=cur[i].c; if(L>=11){l11+=cur[i].c; if(T>=TK-1e-9)gel11+=cur[i].c;} dist[i].t=T; dist[i].c=cur[i].c; }
  qsort(dist,n,sizeof(D),cmpD);
  double qs[3]={0.5,0.95,0.99}, qv[3]; for(int j=0;j<3;j++){ long double acc=0; qv[j]=dist[n-1].t; for(size_t i=0;i<n;i++){ acc+=dist[i].c; if(acc>=qs[j]*(long double)tot){qv[j]=dist[i].t;break;} } }
  printf("exact %s p %d states %zu maxstates %zu total %llu ge %llu l11 %llu gel11 %llu P_ge %.10f P_l11 %.10f P_ge_given_l11 %.10f median %.6f q95 %.6f q99 %.6f\n",
    FORM,P,n,maxst,tot,ge,l11,gel11,(double)ge/tot,(double)l11/tot,l11?(double)gel11/l11:-1.0,qv[0],qv[1],qv[2]);
  return 0;
}
