// Week 33 measurement: 0/1 knapsack dynamic programming, work vs capacity W.
// Own code, own seeded data, no outside sources. Build: clang -O2 -o knapsack knapsack.c
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

static uint64_t s;
static uint64_t rnd(void){ s ^= s<<13; s ^= s>>7; s ^= s<<17; return s; }   // xorshift64, fixed seed

static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+t.tv_nsec*1e-9; }

// 1-D table, counts every cell visited (the "work").
static int64_t dp1(int n,const int64_t*w,const int64_t*v,int64_t W,uint64_t*cells){
  int64_t*t=calloc(W+1,sizeof(int64_t)); uint64_t c=0;
  for(int i=0;i<n;i++) for(int64_t j=W;j>=w[i];j--){ int64_t a=t[j-w[i]]+v[i]; if(a>t[j]) t[j]=a; c++; }
  int64_t r=t[W]; free(t); *cells=c; return r;
}
// Independent second method 1: full 2-D table (small W only).
static int64_t dp2(int n,const int64_t*w,const int64_t*v,int64_t W){
  int64_t*t=calloc((size_t)(n+1)*(W+1),sizeof(int64_t));
  for(int i=1;i<=n;i++) for(int64_t j=0;j<=W;j++){
    int64_t a=t[(size_t)(i-1)*(W+1)+j];
    if(j>=w[i-1]){ int64_t b=t[(size_t)(i-1)*(W+1)+j-w[i-1]]+v[i-1]; if(b>a) a=b; }
    t[(size_t)i*(W+1)+j]=a; }
  int64_t r=t[(size_t)n*(W+1)+W]; free(t); return r;
}
// Independent second method 2: brute force over all subsets (n<=20).
static int64_t brute(int n,const int64_t*w,const int64_t*v,int64_t W){
  int64_t best=0; for(uint32_t m=0;m<(1u<<n);m++){ int64_t sw=0,sv=0; for(int i=0;i<n;i++) if(m>>i&1){sw+=w[i];sv+=v[i];}
    if(sw<=W&&sv>best) best=sv; } return best;
}
static void gen(int n,int64_t W,int64_t*w,int64_t*v){
  for(int i=0;i<n;i++){ w[i]=W/100+1+(int64_t)(rnd()%(uint64_t)(W/10+1)); v[i]=1+(int64_t)(rnd()%1000); }
}
int main(void){
  // 1) correctness: 200 small random instances, three methods agree
  int bad=0,ok=0;
  for(int k=0;k<200;k++){ s=1000+k; int n=12+k%9; int64_t W=200+(rnd()%2000); int64_t w[20],v[20]; 
    for(int i=0;i<n;i++){ w[i]=1+(int64_t)(rnd()%(W/3+1)); v[i]=1+(int64_t)(rnd()%500);} 
    uint64_t c; int64_t a=dp1(n,w,v,W,&c),b=dp2(n,w,v,W),d=brute(n,w,v,W);
    if(a==b&&b==d) ok++; else bad++; }
  printf("CORRECTNESS agree=%d disagree=%d\n",ok,bad);
  // 2) work and time vs capacity, n=50 items, 5 repeats, same seed per W
  printf("W,digits,n,cells,cells_expected,min_s,median_s,ns_per_cell,answer\n");
  int n=50; int64_t Ws[]={1000,10000,100000,1000000,10000000,100000000};
  for(int a=0;a<6;a++){ int64_t W=Ws[a]; double ts[5]; uint64_t cells=0; int64_t ans=0, ans0=-1; 
    for(int r=0;r<5;r++){ s=424242; int64_t w[50],v[50]; gen(n,W,w,v); double t0=now(); ans=dp1(n,w,v,W,&cells); ts[r]=now()-t0; if(ans0<0)ans0=ans; else if(ans!=ans0) printf("# NONDETERMINISTIC\n"); }
    for(int i=0;i<5;i++) for(int j=i+1;j<5;j++) if(ts[j]<ts[i]){double x=ts[i];ts[i]=ts[j];ts[j]=x;}
    // expected cells = sum over items of (W - w_i + 1)
    s=424242; int64_t w[50],v[50]; gen(n,W,w,v); uint64_t e=0; for(int i=0;i<n;i++) e+=(uint64_t)(W-w[i]+1);
    int dg=0; for(int64_t x=W;x>0;x/=10) dg++;
    printf("%lld,%d,%d,%llu,%llu,%.6f,%.6f,%.3f,%lld\n",(long long)W,dg,n,(unsigned long long)cells,(unsigned long long)e,ts[0],ts[2],ts[2]/cells*1e9,(long long)ans);
    fflush(stdout); }
  return 0; }
