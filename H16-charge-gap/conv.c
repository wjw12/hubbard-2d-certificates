/* Exact convolution kernel for check.py.  Integer arithmetic only.
   stdin:  M N  followed by b[i][j], 0<=j<=i<=M  (unsigned 64-bit integers, one value per orbit of the square group)
   stdout: for 1<=i<=N, 0<=j<=i:  i j hi lo   with  hi*2^64+lo =
     sum_{c != 0,B, |c|_inf<=M/2} { b(c) [sum+max]_{x in N(c)\{0,B}, |c|<=|B-x|} b(B-x)
                                  + b(B-c) [sum+max]_{x in N(c)\{0,B}, |x|>|B-c|} b(x) },   B=(i,j).
   check.py proves beforehand that no sum exceeds the range of the types. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
static int M,N,S; static u64 *b;
#define AT(x,y) b[((x)+M)*S+(y)+M]
int main(void){
  if(scanf("%d %d",&M,&N)!=2||M<4||M%2||N<1||N+M/2+1>M) return 2;
  S=2*M+1; b=calloc((size_t)S*S,sizeof(u64)); if(!b) return 3;
  for(int i=0;i<=M;i++) for(int j=0;j<=i;j++){ unsigned long long v; if(scanf("%llu",&v)!=1) return 4;
    for(int s=0;s<8;s++){ int x=(s&1)?-i:i,y=(s&2)?-j:j; if(s&4){int t=x;x=y;y=t;} AT(x,y)=v; } }
  static const int ex[4]={1,-1,0,0},ey[4]={0,0,1,-1}; const int R=M/2;
  for(int p=1;p<=N;p++) for(int q=0;q<=p;q++){
    u128 t=0;
    for(int ci=-R;ci<=R;ci++) for(int cj=-R;cj<=R;cj++){
      if((!ci&&!cj)||(ci==p&&cj==q)) continue;
      int dc=ci*ci+cj*cj, dB=(p-ci)*(p-ci)+(q-cj)*(q-cj); u64 s1=0,m1=0,s2=0,m2=0;
      for(int e=0;e<4;e++){ int x=ci+ex[e],y=cj+ey[e];
        if((!x&&!y)||(x==p&&y==q)) continue;
        if(dc<=(p-x)*(p-x)+(q-y)*(q-y)){ u64 v=AT(p-x,q-y); s1+=v; if(v>m1)m1=v; }
        if(x*x+y*y>dB){ u64 v=AT(x,y); s2+=v; if(v>m2)m2=v; } }
      t+=(u128)(s1+m1)*AT(ci,cj)+(u128)(s2+m2)*AT(p-ci,q-cj); }
    printf("%d %d %llu %llu\n",p,q,(unsigned long long)(t>>64),(unsigned long long)t); }
  return 0; }
