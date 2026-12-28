// Same Metropolis procedure and seeding as ising.c (seed 1): burn 40000 sweeps (10% of 400000), then record the first NREC measured sweeps:
// per-sweep m, and the full configuration at each sweep for the first NCFG sweeps. Output text: "M <m...>" then "C <sweep> <bits>".
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s=88172645463325252ULL;
static inline uint64_t rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
static inline double u(){return (rnd()>>11)*(1.0/9007199254740992.0);}
int main(int c,char**v){
  int L=atoi(v[1]); double T=atof(v[2]); long seed=atol(v[3]); long nrec=atol(v[4]); long ncfg=atol(v[5]); long snapevery=atol(v[6]);
  s^=(uint64_t)(L*1000+T*100+seed*7919)*0x9E3779B97F4A7C15ULL; for(int i=0;i<20;i++)rnd();
  int N=L*L; signed char*g=malloc(N); for(int i=0;i<N;i++)g[i]=1;
  double w0=exp(-4/T), w1=exp(-8/T); long burn=40000, M=N;
  printf("M");
  char*cfg=malloc(1<<26); size_t cl=0; 
  for(long t=0;t<burn+nrec;t++){
    for(int k=0;k<N;k++){
      int i=rnd()%N, x=i%L, y=i/L;
      int nb=g[y*L+(x+1)%L]+g[y*L+(x+L-1)%L]+g[((y+1)%L)*L+x]+g[((y+L-1)%L)*L+x];
      int dE=2*g[i]*nb;
      if(dE<=0||u()<(dE==4?w0:w1)){M-=2*g[i]; g[i]=-g[i];}
    }
    if(t>=burn){ long j=t-burn; printf(" %.4f",(double)M/N);
      if(j<ncfg||(snapevery&&j%snapevery==0)){ cl+=sprintf(cfg+cl,"C %ld ",j); for(int i=0;i<N;i++)cfg[cl++]=g[i]>0?'1':'0'; cfg[cl++]='\n'; } }
  }
  printf("\n%s",cfg); return 0;
}
