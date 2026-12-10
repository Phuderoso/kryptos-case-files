/* fold269.c - cycle 269 / case 252 (I-422): fold-partner key on the 14x7 serpentine grid (Best's fold made invertible).
 * usage: fold269 run  CT [qg.bin|-] [label]            full census of the frozen family on one text (K4, a null or a plant)
 *        fold269 eval qg.bin|- CT < configs            "src cph ap ak ac d sh path fold null orient" per line -> E lines (recount)
 * Frozen in PREREG269.md. Letters A..Z = 0..25 in the text; alphabets AZ / KA only change the arithmetic index.
 * Model: cell i (text letter i) sits on grid cell cell(i); its fold partner is the text letter j on the mirror cell (H: rows, V: columns, HV: both);
 * partner is the null slot -> j=-1; self-mirrored cell -> j=-2 (both: key index 0). Key index of a cell = index of the partner's letter
 * in the key alphabet. c = f(p,k): V: xp+xk+d, B: xk-xp+d, VB: xp-xk+d (mod 26), xp/xk/xc = index in the plain/key/cipher alphabet.
 * Sources: S1 key = partner plaintext (symmetric); S2 key = partner ciphertext (symmetric); S3a first: partner plaintext, second: first's ciphertext
 * (c_f=f(p_f,p_s), c_s=f(p_s,c_f)); S3b first: second's ciphertext, second: first's plaintext (c_s=f(p_s,p_f), c_f=f(p_f,c_s)).
 * Pairs are decided by the pair relation PRE[c_f][c_s] = list of (p_f,p_s) that produce (c_f,c_s); a pair with an empty list is
 * infeasible for ANY plaintext (crib-free). Cribs: EASTNORTHEAST 21..33, BERLINCLOCK 63..73 (0-based). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#ifdef _OPENMP
#include <omp.h>
#else
#define omp_get_max_threads() 1
#define omp_get_thread_num() 0
#endif
#define NT 97
static const char *KA="KRYPTOSABCDEFGHIJLMNQUVWXZ";
static int AL[2][26], ALI[2][26]; /* AL[a][letter]=index ; ALI[a][index]=letter */
static int crib[NT]; static int CT[NT]; static float *QG=NULL;
static const int SHR[4]={14,7,2,49}, SHC[4]={7,14,49,2};
static const char *SRCN[4]={"S1","S2","S3a","S3b"}, *CPN[3]={"V","B","VB"}, *FN[3]={"H","V","HV"};
typedef struct { int np, f[49], s[49]; int ns, sg[NT]; int sh,path,fold,n,o; } Unit;
static Unit *US, *UO; static int nUS=0, nUO=0;
static int mod26(int x){ x%=26; return x<0?x+26:x; }
static int encx(int cp,int xp,int xk,int d){ return cp==0? mod26(xp+xk+d) : cp==1? mod26(xk-xp+d) : mod26(xp-xk+d); }
static int decx(int cp,int xc,int xk,int d){ return cp==0? mod26(xc-xk-d) : cp==1? mod26(xk+d-xc) : mod26(xc+xk-d); }
/* tables: index tid = ((cp*8)+ap*4+ak*2+ac)*26+d ; src s */
#define NTB 624
static uint16_t *PRE[4][NTB]; static int *PO[4][NTB]; static unsigned char SD[NTB][26]; static unsigned char BIJ[4][NTB];
static void build_tables(void){
  for(int s=0;s<4;s++) for(int tid=0;tid<NTB;tid++){
    int d=tid%26, r=tid/26, ac=r%2, ak=(r/2)%2, ap=(r/4)%2, cp=r/8;
    int *cnt=calloc(677,sizeof(int)); uint16_t *tmp=malloc(676*2*sizeof(uint16_t)); int *cj=malloc(676*sizeof(int));
    int n=0;
    for(int a=0;a<26;a++) for(int b=0;b<26;b++){
      int ci,cj_,pa=a,pb=b;
      if(s==0){ ci=ALI[ac][encx(cp,AL[ap][a],AL[ak][b],d)]; cj_=ALI[ac][encx(cp,AL[ap][b],AL[ak][a],d)]; }
      else if(s==1){ continue; }
      else if(s==2){ ci=ALI[ac][encx(cp,AL[ap][a],AL[ak][b],d)]; cj_=ALI[ac][encx(cp,AL[ap][b],AL[ak][ci],d)]; }
      else { cj_=ALI[ac][encx(cp,AL[ap][b],AL[ak][a],d)]; ci=ALI[ac][encx(cp,AL[ap][a],AL[ak][cj_],d)]; }
      tmp[n]=pa*26+pb; cj[n]=ci*26+cj_; n++;
    }
    if(s==1) for(int ci=0;ci<26;ci++) for(int cj_=0;cj_<26;cj_++){
      int a=ALI[ap][decx(cp,AL[ac][ci],AL[ak][cj_],d)], b=ALI[ap][decx(cp,AL[ac][cj_],AL[ak][ci],d)];
      tmp[n]=a*26+b; cj[n]=ci*26+cj_; n++; }
    for(int i=0;i<n;i++) cnt[cj[i]+1]++;
    for(int i=0;i<676;i++) cnt[i+1]+=cnt[i];
    PO[s][tid]=malloc(677*sizeof(int)); memcpy(PO[s][tid],cnt,677*sizeof(int));
    PRE[s][tid]=malloc((n?n:1)*sizeof(uint16_t)); int *pos=calloc(676,sizeof(int));
    for(int i=0;i<n;i++){ int c=cj[i]; PRE[s][tid][cnt[c]+pos[c]++]=tmp[i]; }
    int bij=1; if(s==1){ unsigned char seen[676]; memset(seen,0,676); for(int i=0;i<n;i++){ if(seen[tmp[i]]) bij=0; seen[tmp[i]]=1; } } else for(int c=0;c<676;c++) if(cnt[c+1]-cnt[c]!=1) bij=0; BIJ[s][tid]=bij;
    free(pos); free(cnt); free(tmp); free(cj);
    if(s==0) for(int c=0;c<26;c++) SD[tid][c]=ALI[ap][decx(cp,AL[ac][c],0,d)];
  }
}
static void cellrc(int sh,int path,int t,int*r,int*c){
  int R=SHR[sh], C=SHC[sh];
  if(path<=2){ int rr=t/C, cc=t%C; if(path==1&&(rr&1)) cc=C-1-cc; if(path==2&&!(rr&1)) cc=C-1-cc; *r=rr; *c=cc; }
  else { int cc=t/R, rr=t%R; if(path==4&&(cc&1)) rr=R-1-rr; if(path==5&&!(cc&1)) rr=R-1-rr; *r=rr; *c=cc; }
}
static void mkunit(Unit*u,int sh,int path,int fold,int n,int o){
  int R=SHR[sh], C=SHC[sh]; int cellof[NT+1]; int txt[512]; for(int i=0;i<512;i++) txt[i]=-9;
  int G[NT];
  for(int i=0;i<NT;i++){ int t=i<n?i:i+1; int r,c; cellrc(sh,path,t,&r,&c); cellof[i]=r*C+c; G[i]=r*C+c; }
  { int rn,cn; cellrc(sh,path,n,&rn,&cn); txt[rn*C+cn]=-1; }
  for(int i=0;i<NT;i++) txt[cellof[i]]=i;
  u->np=0; u->ns=0; u->sh=sh;u->path=path;u->fold=fold;u->n=n;u->o=o;
  int part[NT];
  for(int i=0;i<NT;i++){ int r=cellof[i]/C, c=cellof[i]%C; int r2=(fold==0||fold==2)?R-1-r:r, c2=(fold==1||fold==2)?C-1-c:c;
    int pc=r2*C+c2; part[i]= (pc==cellof[i])?-2: txt[pc]; }
  for(int i=0;i<NT;i++){
    if(part[i]<0){ u->sg[u->ns++]=i; continue; }
    int j=part[i]; int first = (o==0)? (i<j) : (G[i]<G[j]);
    if(first){ u->f[u->np]=i; u->s[u->np]=j; u->np++; }
  }
}
static int unit_eq(Unit*a,Unit*b){ if(a->np!=b->np||a->ns!=b->ns) return 0;
  return !memcmp(a->f,b->f,a->np*sizeof(int))&&!memcmp(a->s,b->s,a->np*sizeof(int))&&!memcmp(a->sg,b->sg,a->ns*sizeof(int)); }
static uint64_t uh(Unit*u){ uint64_t h=1469598103934665603ULL; for(int i=0;i<u->np;i++){ h=(h^(u->f[i]+1))*1099511628211ULL; h=(h^(u->s[i]+1))*1099511628211ULL;} for(int i=0;i<u->ns;i++) h=(h^(u->sg[i]+500))*1099511628211ULL; return h; }
static void build_units(void){
  int cap=7056*2; US=malloc(cap*sizeof(Unit)); UO=malloc(cap*sizeof(Unit)); uint64_t *hs=malloc(cap*8), *ho=malloc(cap*8);
  Unit tmp;
  for(int o=0;o<2;o++) for(int sh=0;sh<4;sh++) for(int path=0;path<6;path++) for(int fold=0;fold<3;fold++) for(int n=0;n<98;n++){
    mkunit(&tmp,sh,path,fold,n,o); uint64_t h=uh(&tmp); int dup=0;
    for(int k=0;k<nUO&&!dup;k++) if(ho[k]==h&&unit_eq(&UO[k],&tmp)) dup=1;
    if(!dup){ UO[nUO]=tmp; ho[nUO++]=h; }
    if(o==0){ dup=0; for(int k=0;k<nUS&&!dup;k++) if(hs[k]==h&&unit_eq(&US[k],&tmp)) dup=1; if(!dup){ US[nUS]=tmp; hs[nUS++]=h; } }
  }
  free(hs); free(ho);
}
typedef struct { int feas, mism, det; int p[NT]; } Res;
static void evalunit(const Unit*u,int s,int tid,const int*ct,Res*R){
  R->feas=1; R->mism=0; R->det=1;
  for(int k=0;k<u->np;k++){
    int f=u->f[k], q=u->s[k]; int cc=ct[f]*26+ct[q]; int lo=PO[s][tid][cc], hi=PO[s][tid][cc+1];
    if(hi==lo){ R->feas=0; R->det=0; return; }
    int best=9, bp=0;
    for(int e=lo;e<hi;e++){ int v=PRE[s][tid][e], a=v/26, b=v%26; int m=(crib[f]>=0&&a!=crib[f])+(crib[q]>=0&&b!=crib[q]); if(m<best){best=m;bp=v;} }
    if(hi-lo>1) R->det=0;
    R->mism+=best; R->p[f]=bp/26; R->p[q]=bp%26;
  }
  for(int k=0;k<u->ns;k++){ int i=u->sg[k]; int a=SD[tid][ct[i]]; R->p[i]=a; R->mism+=(crib[i]>=0&&a!=crib[i]); }
}
static double qscore(const int*p){ double s=0; for(int i=0;i+3<NT;i++) s+=QG[((p[i]*26+p[i+1])*26+p[i+2])*26+p[i+3]]; return s/(NT-3); }
static void pairs_str(const Unit*u,char*buf){ char*b=buf; for(int k=0;k<u->np;k++) b+=sprintf(b,"%d:%d%s",u->f[k],u->s[k],k+1<u->np?",":""); *b=0; }
typedef struct { double q; int s,tid,ui; int mism,det; } Top;
int main(int argc,char**argv){
  if(argc<4){ fprintf(stderr,"usage\n"); return 2; }
  for(int a=0;a<2;a++) for(int i=0;i<26;i++){ int L=a?KA[i]-'A':i; AL[a][L]=i; ALI[a][i]=L; }
  const char*cribE="EASTNORTHEAST",*cribB="BERLINCLOCK"; for(int i=0;i<NT;i++) crib[i]=-1;
  for(int i=0;i<13;i++) crib[21+i]=cribE[i]-'A'; for(int i=0;i<11;i++) crib[63+i]=cribB[i]-'A';
  const char*txt=argv[2]; if(strlen(txt)!=NT){ fprintf(stderr,"CT length\n"); return 2; }
  for(int i=0;i<NT;i++) CT[i]=txt[i]-'A';
  if(strcmp(argv[3],"-")){ QG=malloc(4*456976); FILE*f=fopen(argv[3],"rb"); if(!f||fread(QG,4,456976,f)!=456976) return 1; fclose(f); }
  build_tables(); build_units();
  if(!strcmp(argv[1],"eval")){
    char line[256]; int idx=0;
    while(fgets(line,256,stdin)){ int s,cp,ap,ak,ac,d,sh,path,fold,n,o; if(sscanf(line,"%d %d %d %d %d %d %d %d %d %d %d",&s,&cp,&ap,&ak,&ac,&d,&sh,&path,&fold,&n,&o)!=11) continue;
      Unit u; mkunit(&u,sh,path,fold,n,o); int tid=((cp*8)+ap*4+ak*2+ac)*26+d; Res R; evalunit(&u,s,tid,CT,&R);
      printf("E %d %d %d %d %.5f\n",idx++,R.feas,R.mism,R.det,(R.feas&&R.det&&QG)?qscore(R.p):0.0); }
    return 0; }
  const char*label=argc>4?argv[4]:"X";
  /* census */
  int NCELL=4*3*4; long cn[48][5]; memset(cn,0,sizeof cn); long hist[25]; memset(hist,0,sizeof hist);
  long ncfg=0, nbij[4]={0,0,0,0}; for(int s=0;s<4;s++) for(int t=0;t<NTB;t++) nbij[s]+=BIJ[s][t];
  int NTOP=8; Top top[NTOP]; for(int i=0;i<NTOP;i++) top[i].q=-1e9;
  int maxm_all=-1; int nhit=0;
  int nth=omp_get_max_threads(); Top *ttop=malloc(nth*NTOP*sizeof(Top)); for(int i=0;i<nth*NTOP;i++) ttop[i].q=-1e9;
  long tcn[64][48][5]; memset(tcn,0,sizeof tcn); long thist[64][25]; memset(thist,0,sizeof thist); long tmaxm[64]; for(int i=0;i<64;i++) tmaxm[i]=-1; long tcfg[64]; memset(tcfg,0,sizeof tcfg);
  int hitcap=2000; char **hits=malloc(hitcap*sizeof(char*));
  for(int s=0;s<4;s++){
    Unit*U=(s<2)?US:UO; int nU=(s<2)?nUS:nUO;
    #pragma omp parallel for schedule(dynamic,8)
    for(int ui=0;ui<nU;ui++){
      int th=omp_get_thread_num(); const Unit*u=&U[ui]; int cell=(s*3+u->fold)*4+u->sh;
      Res R;
      for(int tid=0;tid<NTB;tid++){
        evalunit(u,s,tid,CT,&R); tcfg[th]++; tcn[th][cell][0]++;
        if(!R.feas) continue;
        tcn[th][cell][1]++;
        int m=24-R.mism; if(m>tmaxm[th]) tmaxm[th]=m;
        if(R.mism==0) tcn[th][cell][3]++;
        if(R.mism<=1) tcn[th][cell][4]++;
        if(R.mism<=1){
          #pragma omp critical
          { if(nhit<hitcap){ char*b=malloc(4096); int n=sprintf(b,"HIT %s %s %s ap%d ak%d ac%d d%d mism%d det%d unit(sh%d path%d fold%s n%d o%d) pairs=",label,SRCN[s],CPN[tid/26/8],(tid/26/4)%2,(tid/26/2)%2,(tid/26)%2,tid%26,R.mism,R.det,u->sh,u->path,FN[u->fold],u->n,u->o); pairs_str(u,b+n); hits[nhit++]=b; } }
        }
        if(R.det){ tcn[th][cell][2]++; thist[th][m]++;
          if(QG){ double q=qscore(R.p); Top*T=&ttop[th*NTOP]; int w=0; for(int i=1;i<NTOP;i++) if(T[i].q<T[w].q) w=i;
            if(q>T[w].q){ T[w].q=q; T[w].s=s; T[w].tid=tid; T[w].ui=ui; T[w].mism=R.mism; T[w].det=R.det; } } }
      }
    }
  }
  for(int th=0;th<nth;th++){ ncfg+=tcfg[th]; if(tmaxm[th]>maxm_all) maxm_all=tmaxm[th];
    for(int c=0;c<48;c++) for(int k=0;k<5;k++) cn[c][k]+=tcn[th][c][k]; for(int m=0;m<25;m++) hist[m]+=thist[th][m]; }
  /* merge top */
  for(int th=0;th<nth;th++) for(int k=0;k<NTOP;k++){ Top t=ttop[th*NTOP+k]; if(t.q<-1e8) continue; int w=0; for(int i=1;i<NTOP;i++) if(top[i].q<top[w].q) w=i; if(t.q>top[w].q) top[w]=t; }
  long tf=0,td=0,ts=0,t1=0; for(int c=0;c<48;c++){ tf+=cn[c][1]; td+=cn[c][2]; ts+=cn[c][3]; t1+=cn[c][4]; }
  printf("SUM %s units_sym %d units_ord %d configs %ld feasible_free %ld det %ld strict %ld oneW %ld maxm %d bij_tables S1 %ld S2 %ld S3a %ld S3b %ld of %d\n",label,nUS,nUO,ncfg,tf,td,ts,t1,maxm_all,nbij[0],nbij[1],nbij[2],nbij[3],NTB);
  for(int c=0;c<NCELL;c++){ int s=c/12, fo=(c/4)%3, sh=c%4; printf("CELL %s %s %s %dx%d units_cfg %ld feasible_free %ld det %ld strict %ld oneW %ld\n",label,SRCN[s],FN[fo],SHR[sh],SHC[sh],cn[c][0],cn[c][1],cn[c][2],cn[c][3],cn[c][4]); }
  printf("HIST %s",label); for(int m=0;m<25;m++) printf(" %ld",hist[m]); printf("\n");
  for(int i=0;i<NTOP;i++) for(int j=i+1;j<NTOP;j++) if(top[j].q>top[i].q){ Top t=top[i]; top[i]=top[j]; top[j]=t; }
  if(QG) for(int i=0;i<NTOP;i++) if(top[i].q>-1e8){ Unit*U=(top[i].s<2)?US:UO; Unit*u=&U[top[i].ui]; Res R; evalunit(u,top[i].s,top[i].tid,CT,&R);
      char pt[NT+1]; for(int k=0;k<NT;k++) pt[k]='A'+R.p[k]; pt[NT]=0; int tid=top[i].tid;
      printf("BEST %s %d q %.4f %s %s ap%d ak%d ac%d d%d mism%d unit(sh%d path%d fold%s n%d o%d) %s\n",label,i,top[i].q,SRCN[top[i].s],CPN[tid/26/8],(tid/26/4)%2,(tid/26/2)%2,(tid/26)%2,tid%26,R.mism,u->sh,u->path,FN[u->fold],u->n,u->o,pt); }
  for(int i=0;i<nhit;i++) printf("%s\n",hits[i]);
  return 0;
}
