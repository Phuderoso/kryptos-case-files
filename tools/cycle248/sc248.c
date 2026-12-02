/* Cycle 248 (PREREG248, I-430): exact 24/24 crib scan of order-defined grid transpositions (perms248.bin, 97 x int16 LE per
   row, pt index -> ct index) x substitution layers: periodic key p 1-24, forms V (c=p+k) B (c=k-p) A (c=p-k), alphabets
   (pt,ct) AZ/AZ KA/KA AZ/KA KA/AZ, key index by ct position (T) or pt position (S); plus M = arbitrary monoalphabetic
   substitution (partial bijection on the 24 crib pairs).  usage: sc248 perms.bin texts.tsv > hits.tsv
   texts.tsv: label<TAB>97-letter ct.  Output: per text 'COUNT label total perV.. ' and 'HIT label perm alph form p ord'. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const char *AZ="ABCDEFGHIJKLMNOPQRSTUVWXYZ", *KA="KRYPTOSABCDEFGHIJLMNQUVWXZ";
static const char *CR1="EASTNORTHEAST", *CR2="BERLINCLOCK";
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); fseek(f,0,SEEK_END); long n=ftell(f)/(97*2); fseek(f,0,SEEK_SET);
  short*P=malloc(n*97*2); if(fread(P,2,n*97,f)!=(size_t)(n*97)) return 1; fclose(f);
  int ci[24]; char cp[24]; for(int i=0;i<13;i++){ci[i]=21+i;cp[i]=CR1[i];} for(int i=0;i<11;i++){ci[13+i]=63+i;cp[13+i]=CR2[i];}
  int idxAZ[26],idxKA[26]; for(int i=0;i<26;i++){idxAZ[AZ[i]-'A']=i; idxKA[KA[i]-'A']=i;}
  FILE*t=fopen(argv[2],"r"); char lab[64],ct[256];
  while(fscanf(t,"%63s %255s",lab,ct)==2){
    long tot=0, byform[5]={0}, mono=0;
    for(long q=0;q<n;q++){
      short*s=P+q*97; int cl[24]; for(int k=0;k<24;k++) cl[k]=ct[s[ci[k]]]-'A';
      /* mono */
      { int f1[26],f2[26]; memset(f1,-1,sizeof f1); memset(f2,-1,sizeof f2); int ok=1;
        for(int k=0;k<24&&ok;k++){int a=cp[k]-'A',b=cl[k]; if(f1[a]<0&&f2[b]<0){f1[a]=b;f2[b]=a;} else if(f1[a]!=b||f2[b]!=a) ok=0;}
        if(ok){mono++;tot++; printf("HIT\t%s\t%ld\tM\tM\t0\t-\n",lab,q);} }
      for(int al=0;al<4;al++){
        int *PI=(al==0||al==2)?idxAZ:idxKA, *CI=(al==0||al==3)?idxAZ:idxKA;
        int x[24],y[24]; for(int k=0;k<24;k++){x[k]=PI[cp[k]-'A']; y[k]=CI[cl[k]];}
        for(int fm=0;fm<3;fm++){ int v[24]; for(int k=0;k<24;k++) v[k]= fm==0?(y[k]-x[k]+26)%26: fm==1?(y[k]+x[k])%26:(x[k]-y[k]+26)%26;
          for(int o=0;o<2;o++) for(int p=1;p<=24;p++){
            int key[24]; for(int r=0;r<p;r++) key[r]=-1; int ok=1;
            for(int k=0;k<24&&ok;k++){ int pos=o==0? s[ci[k]] : ci[k]; int r=pos%p; if(key[r]<0) key[r]=v[k]; else if(key[r]!=v[k]) ok=0; }
            if(ok){tot++; byform[fm]++; printf("HIT\t%s\t%ld\t%s\t%c\t%d\t%c\n",lab,q,al==0?"AZ":al==1?"KA":al==2?"AZKA":"KAAZ","VBA"[fm],p,o==0?'T':'S');}
          }}
      }
    }
    printf("COUNT\t%s\t%ld\tV %ld B %ld A %ld M %ld\tperms %ld\n",lab,tot,byform[0],byform[1],byform[2],mono,n); fflush(stdout);
  }
  return 0;
}
