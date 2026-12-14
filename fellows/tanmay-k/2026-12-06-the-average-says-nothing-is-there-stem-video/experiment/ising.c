// 2D Ising, Metropolis, periodic, J=1, kB=1, h=0. Prints per-T: mean m, mean |m|, flips of sign of m per 1e6 sweeps.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s=88172645463325252ULL;
static inline uint64_t rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
static inline double u(){return (rnd()>>11)*(1.0/9007199254740992.0);}
int main(int c,char**v){
  int L=atoi(v[1]); double T=atof(v[2]); long sweeps=atol(v[3]); long seed=c>4?atol(v[4]):0; s^=(uint64_t)(L*1000+T*100+seed*7919)*0x9E3779B97F4A7C15ULL; long hist[41]={0}; for(int i=0;i<20;i++)rnd();
  int N=L*L; signed char*g=malloc(N); for(int i=0;i<N;i++)g[i]=1; // cold start up
  double w[3]; w[0]=exp(-4/T); w[1]=exp(-8/T); // dE=4,8
  long burn=sweeps/10, nm=0, flips=0; double sm=0,sa=0,sa2=0; int sg=1; long M=N;
  for(long t=0;t<sweeps+burn;t++){
    for(int k=0;k<N;k++){
      int i=rnd()%N, x=i%L, y=i/L;
      int nb=g[y*L+(x+1)%L]+g[y*L+(x+L-1)%L]+g[((y+1)%L)*L+x]+g[((y+L-1)%L)*L+x];
      int dE=2*g[i]*nb;
      if(dE<=0||u()<(dE==4?w[0]:w[1])){M-=2*g[i]; g[i]=-g[i];}
    }
    if(t>=burn){double m=(double)M/N; sm+=m; hist[(int)lround((m+1)*20)]++; sa+=fabs(m); sa2+=m*m; nm++; int ns=(m>0)-(m<0); if(ns&&ns!=sg){flips++;sg=ns;}}
  }
  printf("%d %.3f %ld %.4f %.4f %.4f %ld %ld |",L,T,seed,sm/nm,sa/nm,sa2/nm,flips,nm); for(int i=0;i<41;i++)printf(" %ld",hist[i]); printf("\n");
}
