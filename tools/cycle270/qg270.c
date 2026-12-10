/* Cycle 270 (PREREG270 Part Q): English-score step for the corrected K2 word-length windows, direct scope (no transposition).
   Every X, Y in themed144.bin (144 x 144), every window w of keys270.bin, forms 0 Vig c=Y[x(p)+k], 1 variant c=Y[x(p)-k], 2 Beaufort c=Y[k-x(p)]
   (same forms as gn217). Decrypt all 97 letters and score: mean log10 quadgram over the 94 quadgrams (house table qg.bin, 26^4 float32 LE).
   Also counts crib agreement (24 seats: 0-based 21-33 EASTNORTHEAST, 63-73 BERLINCLOCK) of each decrypt.
   usage: qg270 CT themed.bin keys.bin qg.bin Tstar
   output: 'B score X Y form w agree plaintext' for the best 5 configurations; 'A' best crib agreement and its count;
           'S configs n_ge_Tstar max_score' summary line. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N 97
static unsigned char* rd(const char*fn,long*n,int rec){FILE*f=fopen(fn,"rb");if(!f){perror(fn);exit(1);}fseek(f,0,SEEK_END);long s=ftell(f);rewind(f);
  unsigned char*b=malloc(s);if(fread(b,1,s,f)!=(size_t)s)exit(1);fclose(f);*n=s/rec;return b;}
typedef struct{float s;int x,y,f,ag;long w;} Best;
static void ins(Best*b,Best v){ if(v.s<=b[4].s)return; int i=4; while(i>0&&b[i-1].s<v.s){b[i]=b[i-1];i--;} b[i]=v; }
int main(int argc,char**argv){
  if(argc<6){fprintf(stderr,"usage\n");return 1;}
  int C[N]; for(int i=0;i<N;i++)C[i]=argv[1][i]-'A';
  long na,nw,nq; unsigned char*A=rd(argv[2],&na,26),*K=rd(argv[3],&nw,N); float*Q=(float*)rd(argv[4],&nq,4); float Ts=atof(argv[5]);
  if(nq!=26*26*26*26){fprintf(stderr,"qg size\n");return 1;}
  int PT[N]; for(int i=0;i<N;i++)PT[i]=-1; const char*c1="EASTNORTHEAST",*c2="BERLINCLOCK";
  for(int j=0;j<13;j++)PT[21+j]=c1[j]-'A'; for(int j=0;j<11;j++)PT[63+j]=c2[j]-'A';
  unsigned char*AI=malloc(na*26); for(long a=0;a<na;a++)for(int i=0;i<26;i++)AI[a*26+A[a*26+i]]=i;
  Best gb[5]; for(int i=0;i<5;i++){gb[i].s=-1e9f;} long long nge=0,cfg=0,agc[25]={0};
  #pragma omp parallel
  { Best lb[5]; for(int i=0;i<5;i++)lb[i].s=-1e9f; long long lnge=0,lcfg=0,lag[25]={0};
    #pragma omp for schedule(dynamic,4)
    for(long xy=0;xy<na*na;xy++){ long x=xy/na,y=xy%na; const unsigned char*X=A+x*26; int cy[N]; for(int i=0;i<N;i++)cy[i]=AI[y*26+C[i]];
      for(long w=0;w<nw;w++){ const unsigned char*k=K+w*N;
        for(int f=0;f<3;f++){ int p[N],ag=0; lcfg++;
          for(int i=0;i<N;i++){int xp= f==0?cy[i]-k[i]+26: f==1?cy[i]+k[i]: k[i]-cy[i]+26; p[i]=X[xp%26];}
          for(int i=21;i<34;i++)ag+=(p[i]==PT[i]); for(int i=63;i<74;i++)ag+=(p[i]==PT[i]); lag[ag]++;
          float s=0; int idx=(p[0]*26+p[1])*26+p[2];
          for(int i=3;i<N;i++){ idx=(idx%17576)*26+p[i]; s+=Q[idx]; }
          s/=94.0f; if(s>=Ts)lnge++;
          if(s>lb[4].s){Best v={s,(int)x,(int)y,f,ag,w}; ins(lb,v);} } } }
    #pragma omp critical
    { for(int i=0;i<5;i++)ins(gb,lb[i]); nge+=lnge; cfg+=lcfg; for(int i=0;i<25;i++)agc[i]+=lag[i]; } }
  for(int b=0;b<5;b++){ const unsigned char*X=A+gb[b].x*26; const unsigned char*k=K+gb[b].w*N; char t[N+1]; t[N]=0;
    for(int i=0;i<N;i++){int cy=AI[gb[b].y*26+C[i]]; int f=gb[b].f; int xp= f==0?cy-k[i]+26: f==1?cy+k[i]: k[i]-cy+26; t[i]='A'+X[xp%26];}
    printf("B %.4f X=%d Y=%d form=%d w=%ld agree=%d %s\n",gb[b].s,gb[b].x,gb[b].y,gb[b].f,gb[b].w,gb[b].ag,t); }
  int am=24; while(am>0&&agc[am]==0)am--; printf("A best_agree=%d count=%lld\n",am,agc[am]);
  printf("S configs=%lld n_ge_Tstar=%lld max_score=%.4f\n",cfg,nge,gb[0].s);
  return 0;}
