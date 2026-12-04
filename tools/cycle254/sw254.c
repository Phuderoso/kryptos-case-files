/* Cycle 254 (case 239, PREREG254): substitution + small constant key (Quagmire I-IV forms), look-elsewhere (I-452).
 * Scope S = alpha.bin (86,731 house alphabets) + themed144.bin (144) + AZ identity. sigma = alphabet X (index i -> letter X[i]), Xi = inverse.
 * Maps (u from CT letter c, v from PT letter p; diff d = (u - v) mod 26; all 24 crib seats):
 *  1 u=c      v=Xi[p]  (Quagmire I)    2 u=c      v=X[p]
 *  3 u=Xi[c]  v=p      (Quagmire II)   4 u=X[c]   v=p
 *  5 u=Xi[c]  v=Xi[p]  (Quagmire III)  6 u=X[c]   v=X[p]
 *  7 u=Yi[c]  v=Xi[p]  (Quagmire IV, X,Y both from themed144, 144x144 ordered pairs)   8 u=Y[c] v=X[p]
 * Cell (sigma/pair, map, w in 0..3, key shift k in 0..25): h = #seats with cyclic |d - k| <= w. Score = -log10 P(Bin(24,(2w+1)/26) >= h). T = max over cells.
 * Usage: sw254 eval  alpha themed CT97 [full]  -> prints per-w max h, per-map max T, T, argmax
 *        sw254 null  alpha themed CT97 KIND SEED R0 R1 -> per replicate "r T h0 h1 h2 h3"   (KIND N1 shuffled CT, N2 permuted crib PT)
 *        sw254 cell  alpha themed CT97 id map k w -> h (id: 0..86730 alpha, 86731..86874 themed, 86875 AZ; for map 7/8 id=x*144+y themed indices) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
static const char *CRIB = "EASTNORTHEAST" "BERLINCLOCK";
static int POS[24]; static int PT[24];
static unsigned char *AL, *TH; static int NA = 86731, NT = 144;
static double LT[4][25];
static uint64_t sm(uint64_t *s){uint64_t z=(*s+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
static uint64_t RS[4];
static uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static uint64_t nx(void){uint64_t r=rotl(RS[1]*5,7)*9,t=RS[1]<<17;RS[2]^=RS[0];RS[3]^=RS[1];RS[1]^=RS[2];RS[0]^=RS[3];RS[2]^=t;RS[3]=rotl(RS[3],45);return r;}
static void seedr(uint64_t seed, uint64_t r){uint64_t s=seed*1000003ULL+r*7919ULL+12345; for(int i=0;i<4;i++)RS[i]=sm(&s);}
static int rnd(int n){return (int)(nx()%(uint64_t)n);}
static void init(void){
  int p=0; for(int i=21;i<34;i++)POS[p++]=i; for(int i=63;i<74;i++)POS[p++]=i;
  for(int i=0;i<24;i++)PT[i]=CRIB[i]-'A';
  for(int w=0;w<4;w++){double q=(2.0*w+1)/26; for(int h=0;h<=24;h++){double s=0;for(int k=h;k<=24;k++){double c=exp(lgamma(25)-lgamma(k+1)-lgamma(25-k)+k*log(q)+(24-k)*log1p(-q));s+=c;} LT[w][h]=-log10(s);}}
}
static unsigned char *rd(const char*f,int n){unsigned char*b=malloc((size_t)n*26);FILE*F=fopen(f,"rb");if(!F||fread(b,26,n,F)!=(size_t)n){fprintf(stderr,"read %s\n",f);exit(2);}fclose(F);return b;}
/* best h per w for one histogram; also argmax k */
static inline void hist_best(const int*H,int*mh,int*mk){
  for(int k=0;k<26;k++){int c=H[k]; /* w=0 */ if(c>mh[0]){mh[0]=c;mk[0]=k;}
    int s=c; for(int w=1;w<4;w++){s+=H[(k+w)%26]+H[(k-w+26)%26]; if(s>mh[w]){mh[w]=s;mk[w]=k;}}}
}
typedef struct {int mh[4]; int id[4]; int mp[4]; int mk[4]; } Best;
static void scan(const int*ct, Best*B, double*mapT){
  for(int w=0;w<4;w++){B->mh[w]=-1;B->id[w]=-1;B->mp[w]=0;B->mk[w]=0;}
  for(int m=1;m<=8;m++)mapT[m]=0;
  unsigned char XI[26], YI[26]; int H[26];
  int nS = NA+NT+1;
  for(int id=0; id<nS; id++){
    const unsigned char*X; unsigned char Xi[26];
    if(id<NA)X=AL+(size_t)id*26; else if(id<NA+NT)X=TH+(size_t)(id-NA)*26; else {static unsigned char az[26]; for(int i=0;i<26;i++)az[i]=i; X=az;}
    for(int i=0;i<26;i++)Xi[X[i]]=i;
    for(int m=1;m<=6;m++){
      memset(H,0,sizeof H);
      for(int s=0;s<24;s++){int c=ct[POS[s]],p=PT[s],u,v;
        switch(m){case 1:u=c;v=Xi[p];break;case 2:u=c;v=X[p];break;case 3:u=Xi[c];v=p;break;case 4:u=X[c];v=p;break;case 5:u=Xi[c];v=Xi[p];break;default:u=X[c];v=X[p];}
        H[(u-v+26)%26]++;}
      int mh[4]={-1,-1,-1,-1},mk[4]={0,0,0,0}; hist_best(H,mh,mk);
      for(int w=0;w<4;w++){double t=LT[w][mh[w]]; if(t>mapT[m])mapT[m]=t; if(mh[w]>B->mh[w]){B->mh[w]=mh[w];B->id[w]=id;B->mp[w]=m;B->mk[w]=mk[w];}}
    }
  }
  for(int x=NA;x<NA+NT;x++){const unsigned char*X=TH+(size_t)(x-NA)*26; unsigned char Xi[26]; for(int i=0;i<26;i++)Xi[X[i]]=i;
    for(int y=NA;y<NA+NT;y++){const unsigned char*Y=TH+(size_t)(y-NA)*26; for(int i=0;i<26;i++)YI[Y[i]]=i;
      for(int m=7;m<=8;m++){ memset(H,0,sizeof H);
        for(int s=0;s<24;s++){int c=ct[POS[s]],p=PT[s]; int u=(m==7)?YI[c]:Y[c], v=(m==7)?Xi[p]:X[p]; H[(u-v+26)%26]++;}
        int mh[4]={-1,-1,-1,-1},mk[4]={0,0,0,0}; hist_best(H,mh,mk);
        for(int w=0;w<4;w++){double t=LT[w][mh[w]]; if(t>mapT[m])mapT[m]=t; if(mh[w]>B->mh[w]){B->mh[w]=mh[w];B->id[w]=(x-NA)*144+(y-NA);B->mp[w]=m;B->mk[w]=mk[w];}}
      }}}
}
static double Tof(Best*B){double T=0;for(int w=0;w<4;w++){double t=LT[w][B->mh[w]];if(t>T)T=t;}return T;}
static void parse(const char*s,int*ct){for(int i=0;i<97;i++)ct[i]=s[i]-'A';}
int main(int argc,char**argv){
  init(); if(argc<5){fprintf(stderr,"usage\n");return 1;}
  AL=rd(argv[2],NA); TH=rd(argv[3],NT); int ct[97]; parse(argv[4],ct);
  if(!strcmp(argv[1],"eval")){Best B;double mT[9];scan(ct,&B,mT);
    printf("T %.9f\n",Tof(&B)); for(int w=0;w<4;w++)printf("w %d maxh %d id %d map %d k %d tail %.9f\n",w,B.mh[w],B.id[w],B.mp[w],B.mk[w],LT[w][B.mh[w]]);
    for(int m=1;m<=8;m++)printf("map %d T %.9f\n",m,mT[m]); return 0;}
  if(!strcmp(argv[1],"cell")){int id=atoi(argv[5]),m=atoi(argv[6]),k=atoi(argv[7]),w=atoi(argv[8]);
    unsigned char X[26],Xi[26],Y[26],Yi[26];
    #define LOAD(dst,inv,i) do{const unsigned char*q=((i)<NA)?AL+(size_t)(i)*26:(((i)<NA+NT)?TH+(size_t)((i)-NA)*26:NULL); for(int z=0;z<26;z++){dst[z]=q?q[z]:z; inv[dst[z]]=z;}}while(0)
    if(m>=7){LOAD(X,Xi,NA+id/144);LOAD(Y,Yi,NA+id%144);} else LOAD(X,Xi,id);
    int h=0; for(int s=0;s<24;s++){int c=ct[POS[s]],p=PT[s],u,v;
      switch(m){case 1:u=c;v=Xi[p];break;case 2:u=c;v=X[p];break;case 3:u=Xi[c];v=p;break;case 4:u=X[c];v=p;break;case 5:u=Xi[c];v=Xi[p];break;case 6:u=X[c];v=X[p];break;case 7:u=Yi[c];v=Xi[p];break;default:u=Y[c];v=X[p];}
      int d=((u-v-k)%26+26)%26; if(d>13)d=26-d; if(d<=w)h++;}
    printf("%d\n",h);return 0;}
  if(!strcmp(argv[1],"null")){const char*kind=argv[5];uint64_t seed=strtoull(argv[6],0,10);int r0=atoi(argv[7]),r1=atoi(argv[8]);
    for(int r=r0;r<r1;r++){seedr(seed,r);int c2[97];memcpy(c2,ct,sizeof ct);
      if(!strcmp(kind,"N1")){for(int i=96;i>0;i--){int j=rnd(i+1);int t=c2[i];c2[i]=c2[j];c2[j]=t;}}
      else {int save[24];memcpy(save,PT,sizeof save);for(int i=23;i>0;i--){int j=rnd(i+1);int t=PT[i];PT[i]=PT[j];PT[j]=t;}
        Best B;double mT[9];scan(c2,&B,mT);printf("%d %.9f %d %d %d %d\n",r,Tof(&B),B.mh[0],B.mh[1],B.mh[2],B.mh[3]);fflush(stdout);memcpy(PT,save,sizeof save);continue;}
      Best B;double mT[9];scan(c2,&B,mT);printf("%d %.9f %d %d %d %d\n",r,Tof(&B),B.mh[0],B.mh[1],B.mh[2],B.mh[3]);fflush(stdout);}
    return 0;}
  return 1;}
