/* Cycle 252 (PREREG252, I-443): gn252 = gn217 model Q with a faster pair loop for the permutation scopes. Same CLI, same hit
   rule, same H / T line format and counts as gn217 (tools/cycle217/gn217.c, sha 97bae55f...d793); direct mode is gn217's code.
   Changes (permutation scopes only): (1) the pair (X, Y, form) loop is run once per (S, dir) and probes both ix indexes, since the
   implied key vector k does not depend on ix; pairforms is still counted per ix as in gn217; (2) the ix 0 index (plaintext-index
   key, independent of S) is built once, the ix 1 index once per (S, dir); (3) only seats 0-3 / 13-16 are computed before the
   probe, filtered by an occupancy bitmap; the 24-seat agreement is computed only on a probe hit; (4) strlen(CT) == 97 is checked
   (I-437). Hit <=> >= 23 of 24 crib seats; a cell found via both 4-seat indexes is counted once (pass B skips A-exact windows).
   usage: gn252 CT perms.bin|x Xalpha.bin Yalpha.bin keys.bin rowstride rowoff [maxprint] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define N 97
#define T4 (26*26*26*26)
static const char *C1="EASTNORTHEAST",*C2="BERLINCLOCK";
static int POS[24],PT[24];
static unsigned char* rd(const char*fn,long*n,int rec){FILE*f=fopen(fn,"rb");if(!f){perror(fn);exit(1);}fseek(f,0,SEEK_END);long s=ftell(f);rewind(f);
  unsigned char*b=malloc(s);if(fread(b,1,s,f)!=(size_t)s)exit(1);fclose(f);*n=s/rec;return b;}
static inline int t4(const int*v){return ((v[0]*26+v[1])*26+v[2])*26+v[3];}
typedef struct{int*headA,*headB,*nxA,*nxB,*tA,*tB;uint64_t*bA,*bB;} Idx;
static Idx mkidx(long nw){Idx I; I.headA=malloc(T4*sizeof(int));I.headB=malloc(T4*sizeof(int));for(int i=0;i<T4;i++)I.headA[i]=I.headB[i]=-1;
  I.nxA=malloc(nw*sizeof(int));I.nxB=malloc(nw*sizeof(int));I.tA=malloc(nw*sizeof(int));I.tB=malloc(nw*sizeof(int));
  I.bA=calloc(T4/64+1,8);I.bB=calloc(T4/64+1,8);return I;}
static void fill(Idx*I,const unsigned char*KS,long nw){ /* KS: nw x 24 seat keys */
  for(long w=0;w<nw;w++){const unsigned char*ks=KS+w*24;int v[4];for(int j=0;j<4;j++)v[j]=ks[j];int a=t4(v);I->tA[w]=a;I->nxA[w]=I->headA[a];I->headA[a]=w;I->bA[a>>6]|=1ULL<<(a&63);
    for(int j=0;j<4;j++)v[j]=ks[13+j];a=t4(v);I->tB[w]=a;I->nxB[w]=I->headB[a];I->headB[a]=w;I->bB[a>>6]|=1ULL<<(a&63);}}
static void clr(Idx*I,long nw){for(long w=0;w<nw;w++){int a=I->tA[w],b=I->tB[w];I->headA[a]=-1;I->headB[b]=-1;I->bA[a>>6]=0;I->bB[b>>6]=0;}}
int main(int argc,char**argv){
  if(argc<8){fprintf(stderr,"usage\n");return 1;}
  if(strlen(argv[1])!=N){fprintf(stderr,"CT length != 97\n");return 1;}
  int C[N]; for(int i=0;i<N;i++)C[i]=argv[1][i]-'A';
  for(int j=0;j<13;j++){POS[j]=21+j;PT[j]=C1[j]-'A';} for(int j=0;j<11;j++){POS[13+j]=63+j;PT[13+j]=C2[j]-'A';}
  int rs=atoi(argv[6]),ro=atoi(argv[7]); long maxprint=argc>8?atol(argv[8]):1000;
  long nx,ny,nw; unsigned char*XA=rd(argv[3],&nx,26),*YA=rd(argv[4],&ny,26),*K=rd(argv[5],&nw,N);
  unsigned char*XI=malloc(nx*26),*YI=malloc(ny*26);
  for(long a=0;a<nx;a++)for(int i=0;i<26;i++)XI[a*26+XA[a*26+i]]=i;
  for(long a=0;a<ny;a++)for(int i=0;i<26;i++)YI[a*26+YA[a*26+i]]=i;
  unsigned char*XP=malloc(nx*24); for(long a=0;a<nx;a++)for(int j=0;j<24;j++)XP[a*24+j]=XI[a*26+PT[j]];
  int direct=!strcmp(argv[2],"x"); long np=1; short*Perm=NULL;
  if(!direct){long b; Perm=(short*)rd(argv[2],&b,2*N); np=b;}
  long long h24=0,h23=0,pf=0,rows=0,printed=0;
  if(direct){ /* gn217 direct code, unchanged */
    int *headA=malloc(T4*sizeof(int)),*headB=malloc(T4*sizeof(int)),*nxA=malloc(nx*sizeof(int)),*nxB=malloc(nx*sizeof(int));
    for(int i=0;i<T4;i++)headA[i]=headB[i]=-1;
    for(long x=0;x<nx;x++){int v[4]; for(int j=0;j<4;j++)v[j]=XP[x*24+j]; int a=t4(v); nxA[x]=headA[a]; headA[a]=x;
      for(int j=0;j<4;j++)v[j]=XP[x*24+13+j]; a=t4(v); nxB[x]=headB[a]; headB[a]=x;}
    unsigned char*YC=malloc(ny*24); for(long y=0;y<ny;y++)for(int j=0;j<24;j++)YC[y*24+j]=YI[y*26+C[POS[j]]];
    #pragma omp parallel for schedule(dynamic,16) reduction(+:h24,h23,pf)
    for(long y=ro;y<ny;y+=rs){ const unsigned char*yc=YC+y*24;
      for(long w=0;w<nw;w++){ int kk[24]; for(int j=0;j<24;j++)kk[j]=K[w*N+POS[j]];
        for(int f=0;f<3;f++){ int u[24]; pf+=nx;
          for(int j=0;j<24;j++)u[j]= f==0?(yc[j]-kk[j]+26)%26: f==1?(yc[j]+kk[j])%26:(kk[j]-yc[j]+26)%26;
          for(int pass=0;pass<2;pass++){ long x= pass==0?headA[t4(u)]:headB[t4(u+13)];
            for(;x>=0;x= pass==0?nxA[x]:nxB[x]){ const unsigned char*xp=XP+x*24; int ag=0,a4=1;
              for(int j=0;j<24;j++)ag+=(xp[j]==u[j]); if(pass==1){for(int j=0;j<4;j++)if(xp[j]!=u[j])a4=0; if(a4)continue;}
              if(ag>=23){ if(ag==24)h24++; else h23++;
                #pragma omp critical
                { if(printed<maxprint){printed++; printf("H perm=-1 dir=0 ix=0 X=%ld Y=%ld form=%d w=%ld agree=%d\n",x,y,f,w,ag);} } } } } } } }
    rows=1;
  } else {
    unsigned char*K0=malloc(nw*24); for(long w=0;w<nw;w++)for(int j=0;j<24;j++)K0[w*24+j]=K[w*N+POS[j]];
    Idx I0=mkidx(nw); fill(&I0,K0,nw);
    #pragma omp parallel reduction(+:h24,h23,pf,rows)
    { Idx I1=mkidx(nw); unsigned char*K1=malloc(nw*24);
      #pragma omp for schedule(dynamic,32)
      for(long q=ro;q<np;q+=rs){ short*P=Perm+q*N; int inv[N]; for(int i=0;i<N;i++)inv[P[i]]=i; rows++;
        for(int dir=0;dir<2;dir++){ int cp[24],cc[24]; for(int j=0;j<24;j++){cp[j]= dir==0?P[POS[j]]:inv[POS[j]]; cc[j]=C[cp[j]];}
          for(long w=0;w<nw;w++)for(int j=0;j<24;j++)K1[w*24+j]=K[w*N+cp[j]];
          fill(&I1,K1,nw);
          for(long y=0;y<ny;y++){ int yc[24]; for(int j=0;j<24;j++)yc[j]=YI[y*26+cc[j]];
            for(long x=0;x<nx;x++){ const unsigned char*xp=XP+x*24;
              for(int f=0;f<3;f++){ pf+=2; int kA[4],kB[4];
                for(int j=0;j<4;j++){int a=yc[j],b=xp[j],c=yc[13+j],d=xp[13+j];
                  kA[j]= f==0?(a-b+26)%26: f==1?(b-a+26)%26:(a+b)%26; kB[j]= f==0?(c-d+26)%26: f==1?(d-c+26)%26:(c+d)%26;}
                int ta=t4(kA),tb=t4(kB);
                for(int ix=0;ix<2;ix++){ Idx*I= ix==0?&I0:&I1; const unsigned char*KS= ix==0?K0:K1;
                  for(int pass=0;pass<2;pass++){ int t= pass==0?ta:tb; uint64_t*bm= pass==0?I->bA:I->bB;
                    if(!((bm[t>>6]>>(t&63))&1))continue;
                    long w= pass==0?I->headA[t]:I->headB[t];
                    for(;w>=0;w= pass==0?I->nxA[w]:I->nxB[w]){ const unsigned char*ks=KS+w*24; int ag=0,a4=1;
                      for(int j=0;j<24;j++){int k= f==0?(yc[j]-xp[j]+26)%26: f==1?(xp[j]-yc[j]+26)%26:(yc[j]+xp[j])%26; ag+=(ks[j]==k);}
                      if(pass==1){for(int j=0;j<4;j++)if(ks[j]!=kA[j])a4=0; if(a4)continue;}
                      if(ag>=23){ if(ag==24)h24++; else h23++;
                        #pragma omp critical
                        { if(printed<maxprint){printed++; printf("H perm=%ld dir=%d ix=%d X=%ld Y=%ld form=%d w=%ld agree=%d\n",q,dir,ix,x,y,f,w,ag);} } } } } } } } }
          clr(&I1,nw); } } }
  }
  printf("T rows=%lld pairforms=%lld windows=%ld hits24=%lld hits23=%lld\n",rows,pf,nw,h24,h23);
  return 0;}
