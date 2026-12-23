/* Integer check of the conditions (C1)-(C3) for check_links.py.  All numbers are fixed-point integers; "up" and "dn" round a product
   up or down, so every quantity on the right-hand side of an inequality is rounded up and every one on the left-hand side down.
   Scales: 2^60 for beta, sqrt2, I, S and ratios; 2^24 for G and phi; 2^58 for f, g/2 and D.
   Input and output: see check_links.py.  Star sums are kept without the factor sqrt2/2, which is applied at the end. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; typedef unsigned __int128 u128; typedef __int128 i128; typedef long long ll;
static int RB,RA,W,BM,N,nb,na,FAR_; static u64 f_lo,gh_up,r2_up,r2_dn,S_up,rlo,rhi,slo,shi; static ll D_up,far_lo;
/* Q/sqrt2 rounded up and down; (a+b)/3 rounded up and a rounded down, a = Q/(1+2Q), b = Q/(2(1-Q)); scale 2^60 */
static u64 qr_up,qr_dn,ab_up,a_dn;
static u64 *bU,*bD,*IU,*GT; static ll *PH; static int RG;
/* beta, G and the weights are <= 2^60 and rhi, shi < 2^61, so the 64-bit sums below (at most three or four terms and a maximum) fit; longer sums have 128 bits.
   ovf is set if a rounded product does not fit into 64 bits; the certificate is then rejected (last output line). */
static int ovf;
static inline u64 up(u64 a,u64 b,int s){ u128 z=((u128)a*b+(((u128)1<<s)-1))>>s; if(z>>64)ovf=1; return (u64)z; }
static inline u64 dn(u64 a,u64 b,int s){ u128 z=((u128)a*b)>>s; if(z>>64)ovf=1; return (u64)z; }
static inline int box(int x,int y,int r){ return abs(x)<=r&&abs(y)<=r; }
static inline int iB(int x,int y){ return box(x,y,RB)?(x+RB)*(2*RB+1)+y+RB:FAR_; }
#define BU(x,y) bU[((x)+RG)*(2*RG+1)+(y)+RG]
#define BD(x,y) bD[((x)+RG)*(2*RG+1)+(y)+RG]
static inline int ix(int l,int ax,int ay,int r){ return (l*na+(ax+RA)*(2*RA+1)+ay+RA)*nb+r; }
static inline u64 G(int l,int ax,int ay,int r){ return box(ax,ay,RA)?GT[ix(l,ax,ay,r)]:(u64)1<<24; }
static const int EX[4]={1,-1,0,0},EY[4]={0,0,1,-1};
/* m(B): smallest value of beta at B and at the neighbours of B other than 0 */
static u64 mU(int x,int y){ u64 m=BU(x,y); for(int e=0;e<4;e++){ int p=x+EX[e],q=y+EY[e]; if((p||q)&&BU(p,q)<m)m=BU(p,q); } return m; }
static u64 mD(int x,int y){ u64 m=BD(x,y); for(int e=0;e<4;e++){ int p=x+EX[e],q=y+EY[e]; if((p||q)&&BD(p,q)<m)m=BD(p,q); } return m; }
/* contexts: 0 = nothing visible; otherwise the link vector A and the next pair vector C, c = its index (FAR_ if outside the box) */
typedef struct{int ax,ay,cx,cy,c;}Ctx; static Ctx *X; static int nX;
/* occupied visible sites */
static int mk[128][128],stamp;
#define MK(x,y) mk[(x)+64][(y)+64]
static int put(int x,int y){ if(MK(x,y)==stamp)return 0; MK(x,y)=stamp; return 1; }
#define OCC(x,y) (MK(x,y)==stamp)
typedef struct{int a,b,p,q;u64 w;}Term; static Term *tm; static int *cen,ncen,*unit; /* terms of star k: cen[k]..cen[k+1]-1 */
static double wst[4]={1e9,1e9,1e9,1e9}; static int bad[4],wx[4],wy[4]; static ll cnt[4];
static void rec(int k,i128 lhs,i128 rhs,double scale,int x,int y){ cnt[k]++; if(lhs<rhs)bad[k]++; double s=(double)(lhs-rhs)/scale; if(s<wst[k]){wst[k]=s;wx[k]=x;wy[k]=y;} }
static double wh=1e9; static int badh; static ll cnth;
static void hop(u64 lo,u64 need){ cnth++; if(lo<need)badh++; double q=(double)lo/(double)need; if(q<wh)wh=q; }
/* upper bound of D(lam_1..lam_4) = max{0, (a+b)/3 (s + the two largest of c1,c2,c3) - a s}; each lam is an upper bound with an error of at most 4 units,
   and the derivatives of D lie in [-1,1], so 32 units cover these errors and the rounding below */
static u64 Dfun(const u64*l){ u64 s=l[0]+l[1]+l[2]+l[3],m=0,t=0; for(int k=1;k<4;k++){ u64 p=l[0]+l[k],q=s-p,c=p>q?p-q:q-p; t+=c; if(k==1||c<m)m=c; }
  u64 x=up(s+t-m,ab_up,60)+32,y=dn(s,a_dn,60); return x>y?x-y:0; }
/* sum + max of a star with n leaves of weights w; if all three leaves are free, the padded form with t in [tl,tu] */
static u64 star(const u64*w,int n,u64 tl,u64 tu){ u64 s=0,m=0; for(int i=0;i<n;i++){ u64 v=n==3&&w[i]<tu?tu:w[i]; s+=v; if(w[i]>m)m=w[i]; } if(n<3)return s+m; if(tu>m)m=tu; return s+m-tl; }
/* (C1): pair vector B=(p,q), |B|_inf<=BM, all pairs of contexts */
static void pairs(int p,int q){
  u128 Iw=0; u64 mu[2][4],md[2][4]; int n=0; ncen=0; /* window stars; Iw = lower bound of twice the plain window sum */
  for(int e=0;e<4;e++)for(int s=0;s<2;s++){ int x=s?p+EX[e]:p-EX[e],y=s?q+EY[e]:q-EY[e]; mu[s][e]=(x||y)?mU(x,y):0; md[s][e]=(x||y)?mD(x,y):0; }
  for(int s=0;s<2;s++)for(int i=-W;i<=W;i++)for(int j=-W;j<=W;j++){ int cx=s?p-i:i,cy=s?q-j:j; if((!i&&!j)||(cx==p&&cy==q&&!s)||(s&&!cx&&!cy))continue;
    u64 sm=0,mx=0; unit[ncen]=-1; if(abs(i)+abs(j)==1)for(int e=0;e<4;e++)if(EX[e]==(s?-i:i)&&EY[e]==(s?-j:j))unit[ncen]=4*s+e; cen[ncen++]=n;
    for(int e=0;e<4;e++){ int lx=cx+EX[e],ly=cy+EY[e]; if((!lx&&!ly)||(lx==p&&ly==q))continue;
      int ax=s?lx:cx,ay=s?ly:cy,bx=s?cx:lx,by=s?cy:ly; int da=ax*ax+ay*ay,db=(p-bx)*(p-bx)+(q-by)*(q-by); if(s?!(da>db):!(da<=db))continue;
      u64 v=dn(BD(ax,ay),BD(p-bx,q-by),60); sm+=v; if(v>mx)mx=v;
      Term*t=&tm[n++]; t->a=(ax+64)*128+ay+64; t->b=(bx+64)*128+by+64; t->p=iB(ax,ay); t->q=iB(p-bx,q-by);
      t->w=up(up(BU(ax,ay),BU(p-bx,q-by),60),G(t->p,bx-ax,by-ay,t->q),24); }
    Iw+=sm+mx; } cen[ncen]=n;
  u64 full=IU[p*(N+1)+q],Io=full>Iw/2?full-Iw/2:0; int b=iB(p,q); const int*m=&mk[0][0];
  for(int L=0;L<nX;L++)for(int R=0;R<=L;R++){ Ctx l=X[L],r=X[R]; stamp++; int ok=put(0,0)&put(p,q),edges=0;
    if(L){ ok&=put(-l.ax,-l.ay); if(l.c!=FAR_)ok&=put(-l.ax-l.cx,-l.ay-l.cy); } if(R){ ok&=put(p+r.ax,q+r.ay); if(r.c!=FAR_)ok&=put(p+r.ax+r.cx,q+r.ay+r.cy); }
    if(!ok)continue;
    u64 gl=L?G(l.c,l.ax,l.ay,b):1<<24,gr=R?G(b,r.ax,r.ay,r.c):1<<24, base_lo=dn(dn(BD(p,q),gl,24),gr,24),base_up=up(up(BU(p,q),gl,24),gr,24); u128 rhs=0;
    u64 need=up(base_up,gh_up,58),tl[8]={0},tu[8]={0}; int nl[8]={0};
    for(int s=0;s<2;s++){ u64 h[4]; int free_=0; for(int e=0;e<4;e++){ int x=EX[e],y=EY[e],cx=s?p+x:x,cy=s?q+y:y; if(OCC(cx,cy)){edges++;continue;}
        int bx=s?p+x:p-x,by=s?q+y:q-y,k=iB(bx,by); u64 g1=L?(s?G(l.c,l.ax,l.ay,k):G(l.c,l.ax+x,l.ay+y,k)):1<<24,g2=R?(s?G(k,r.ax-x,r.ay-y,r.c):G(k,r.ax,r.ay,r.c)):1<<24;
        h[free_]=up(up(BU(bx,by),g1,24),g2,24); rhs+=h[free_++]; hop(dn(dn(BD(bx,by),g1,24),g2,24),need); int c=4*s+e;
        tu[c]=up(up(up(mu[s][e],qr_up,60),g1,24),g2,24); tl[c]=dn(dn(dn(md[s][e],qr_dn,60),g1,24),g2,24); for(int d=0;d<4;d++)nl[c]+=!OCC(cx+EX[d],cy+EY[d]); }
      if(free_==4)rhs+=Dfun(h); }
    if(abs(p)+abs(q)==1) rhs+=up(r2_up,(L&&R)?G(l.c,l.ax+p+r.ax,l.ay+q+r.ay,r.c):1<<24,24);
    u128 ins=0; for(int k=0;k<ncen;k++){ int c=unit[k],nn=0; u64 sm=0,mx=0,wl[4]={0,0,0,0}; for(int i=cen[k];i<cen[k+1];i++){ Term*t=&tm[i]; if(m[t->a]==stamp||m[t->b]==stamp)continue; u64 w=t->w;
        if(L)w=up(w,GT[ix(l.c,l.ax,l.ay,t->p)],24); if(R)w=up(w,GT[ix(t->q,r.ax,r.ay,r.c)],24); sm+=w; if(w>mx)mx=w; if(c>=0)wl[nn++]=w; }
      ins+=c>=0&&nl[c]==3?star(wl,3,tl[c],tu[c]):sm+mx; }
    u64 kl=L?G(l.c,l.ax,l.ay,FAR_):1<<24,kr=R?G(FAR_,r.ax,r.ay,r.c):1<<24; ins+=2*(u128)up(up(Io,kl,24),kr,24); if(ins>>63){cnt[0]++;bad[0]++;continue;}
    rhs+=(up(r2_up,(u64)ins,60)+1)/2;
    i128 br=2*(i128)f_lo-(i128)edges*gh_up; if(L)br+=(i128)PH[ix(b,l.ax,l.ay,l.c)]*((i128)1<<34); if(R)br+=(i128)PH[ix(b,r.ax,r.ay,r.c)]*((i128)1<<34);
    if(br<0||br>>64){cnt[0]++;bad[0]++;continue;}
    rec(0,(i128)(((u128)base_lo*(u64)br)>>58),(i128)rhs,(double)base_lo,p,q); } }
/* first strand (C2): x_1 at 0, context R */
static void strand(u64 Sout){
  for(int R=0;R<nX;R++){ Ctx r=X[R]; stamp++; int ok=put(0,0),edges=0; if(R){ ok&=put(r.ax,r.ay); if(r.c!=FAR_)ok&=put(r.ax+r.cx,r.ay+r.cy); } if(!ok)continue;
    u64 g0=R?G(FAR_,r.ax,r.ay,r.c):1<<24; u128 rhs=0,ins=0; u64 need=up(g0<<36,gh_up,58),h[4],hd[4]={0}; int free_=0;
    for(int e=0;e<4;e++){ int x=EX[e],y=EY[e]; if(OCC(x,y)){edges++;continue;} hd[e]=(R?G(FAR_,r.ax-x,r.ay-y,r.c):1<<24)<<36; rhs+=hd[e]; h[free_++]=hd[e]; hop(hd[e],need); }
    if(free_==4)rhs+=Dfun(h);
    for(int i=-W;i<=W;i++)for(int j=-W;j<=W;j++){ if(OCC(i,j))continue; int k=iB(-i,-j),n=0; u64 w0=up(BU(i,j),R?G(k,r.ax,r.ay,r.c):1<<24,24),wl[4],tl=0,tu=0;
      if(abs(i)+abs(j)==1)for(int e=0;e<4;e++)if(EX[e]==i&&EY[e]==j){ tu=up(hd[e],qr_up,60); tl=dn(hd[e],qr_dn,60); }
      for(int e=0;e<4;e++){ int ax=i+EX[e],ay=j+EY[e]; if(OCC(ax,ay))continue; wl[n++]=up(w0,G(FAR_,i-ax,j-ay,k),24); }
      if(tu)ins+=star(wl,n,tl,tu); else{ u64 sm=0,mx=0; for(int e=0;e<n;e++){sm+=wl[e]; if(wl[e]>mx)mx=wl[e];} ins+=sm+mx; } }
    ins+=2*(u128)up(Sout,g0,24); if(ins>>63){cnt[1]++;bad[1]++;continue;} rhs+=(up(r2_up,(u64)ins,60)+1)/2;
    i128 br=(i128)f_lo-(i128)edges*gh_up-D_up; if(R)br+=(i128)PH[ix(FAR_,r.ax,r.ay,r.c)]*((i128)1<<34); if(br<0||br>>64){cnt[1]++;bad[1]++;continue;}
    rec(1,(i128)(((u128)(g0<<36)*(u64)br)>>58),(i128)rhs,(double)(g0<<36),r.ax,r.ay); } }
/* |B|_inf>BM: smallest value over the contexts of X(A,P) of the proof.
   side: one pair vector B=(p,q), BM<|B|_inf<=N, values as in beta (scale 2^60).
   sidefar: all |B|_inf>N, X/beta(B) from the bounds [rlo,rhi] of beta(B-v)/beta(B) for |v| <= sqrt2 W+1, and [slo,shi] for |v|=1. */
static int place(Ctx l,int L){ stamp++; int ok=put(0,0); if(L){ ok&=put(-l.ax,-l.ay); if(l.c!=FAR_)ok&=put(-l.ax-l.cx,-l.ay-l.cy); } return ok; }
#define OUT (-((i128)1<<100)) /* returned if a number is out of range: the inequality then counts as violated */
static i128 divdn(i128 t,u64 gl){ i128 z=t*((i128)1<<24),h=z/(i128)gl; return h*(i128)gl>z?h-1:h; }
static i128 half2(i128 d){ return d>=0?(i128)(dn(r2_dn,(u64)d,60)/2):-(i128)((up(r2_up,(u64)-d,60)+1)/2); } /* lower bound of d/sqrt2 */
static i128 side(int p,int q,int strict){ i128 best=0; u64 BBu=BU(p,q),BBd=BD(p,q),mu[4],md[4];
  static u64 qu[64][64],qd[64][64]; for(int i=-W-1;i<=W+1;i++)for(int j=-W-1;j<=W+1;j++){ qu[i+W+1][j+W+1]=BU(p-i,q-j); qd[i+W+1][j+W+1]=BD(p-i,q-j); }
  for(int e=0;e<4;e++){ mu[e]=mU(p-EX[e],q-EY[e]); md[e]=mD(p-EX[e],q-EY[e]); }
  for(int L=0;L<nX;L++){ Ctx l=X[L]; if(!place(l,L))continue;
    u64 gl=L?G(l.c,l.ax,l.ay,FAR_):1<<24,need=up(up(BBu,gl,24),gh_up,58),h[4],tl[4]={0},tu[4]={0}; i128 t=0; int edges=0,free_=0;
    for(int e=0;e<4;e++){ int x=EX[e],y=EY[e]; u64 bu=qu[x+W+1][y+W+1],bd=qd[x+W+1][y+W+1]; t+=dn(bd,gl,24); if(OCC(x,y)){edges++;continue;} u64 g=L?G(l.c,l.ax+x,l.ay+y,FAR_):1<<24;
      h[free_]=up(bu,g,24); t-=h[free_++]; hop(dn(bd,g,24),need); tu[e]=up(up(mu[e],qr_up,60),g,24); tl[e]=dn(dn(md[e],qr_dn,60),g,24); }
    if(free_==4)t-=Dfun(h);
    u128 pl=0,ct=0; for(int i=-W;i<=W;i++)for(int j=-W;j<=W;j++){ if(!i&&!j)continue; int k=iB(i,j),da=i*i+j*j,oc=OCC(i,j),n=0; u64 s1=0,m1=0,wl[4]={0,0,0,0},g0=L?G(l.c,l.ax,l.ay,k):1<<24;
      for(int e=0;e<4;e++){ int x=i+EX[e],y=j+EY[e]; if(!x&&!y)continue; int db=(p-x)*(p-x)+(q-y)*(q-y),in=strict?da<db:da<=db; u64 v=in?qd[x+W+1][y+W+1]:0; s1+=v; if(v>m1)m1=v;
        if(oc||OCC(x,y))continue; wl[n++]=in?up(up(up(qu[x+W+1][y+W+1],G(k,x-i,y-j,FAR_),24),BU(i,j),60),g0,24):0; }
      pl+=dn(dn(s1+m1,BD(i,j),60),gl,24); if(oc)continue; int c=-1; if(da==1)for(int e=0;e<4;e++)if(EX[e]==i&&EY[e]==j)c=e;
      if(c>=0)ct+=star(wl,n,tl[c],tu[c]); else{ u64 sm=0,mx=0; for(int e=0;e<n;e++){sm+=wl[e]; if(wl[e]>mx)mx=wl[e];} ct+=sm+mx; } }
    i128 d=(i128)pl-(i128)ct; if((d<0?-d:d)>>63)return OUT; t+=half2(d);
    i128 ph=(L?(i128)PH[ix(FAR_,l.ax,l.ay,l.c)]*((i128)1<<34):0)-(i128)edges*gh_up; if((ph<0?-ph:ph)>>62)return OUT;
    t+=ph<0?-(i128)up(up(BBu,gl,24),(u64)-ph,58):(i128)dn(dn(BBd,gl,24),(u64)ph,58); i128 z=divdn(t,gl); if(!L||z<best)best=z; }
  return best; }
static i128 rt(i128 h,u64 lo,u64 hi){ return h>=0?(i128)dn((u64)h,lo,60):-(i128)up((u64)-h,hi,60); } /* lower bound of h*ratio */
static i128 mulb(i128 z,int i,int j){ return z>=0?(i128)dn((u64)z,BD(i,j),60):-(i128)up((u64)-z,BU(i,j),60); }
static i128 sidefar(void){ i128 best=0;
  for(int L=0;L<nX;L++){ Ctx l=X[L]; if(!place(l,L))continue; u64 gl=L?G(l.c,l.ax,l.ay,FAR_):1<<24,need=up(gl<<36,gh_up,58),hd[4]={0},tl[4]={0},tu[4]={0}; i128 one=(i128)gl<<36,t=0; int edges=0,free_=0; /* scale 2^60 */
    for(int e=0;e<4;e++){ int x=EX[e],y=EY[e]; if(OCC(x,y)){ edges++; t+=rt(one,slo,shi); continue; } u64 g=(L?G(l.c,l.ax+x,l.ay+y,FAR_):1<<24)<<36; t+=rt(one-(i128)g,slo,shi); hop(dn(g,slo,60),need); hd[e]=g; free_++;
      tu[e]=up(up(g,qr_up,60),rhi,60); tl[e]=dn(dn(g,qr_dn,60),rlo,60); }
    if(free_==4){ u64 w=0; for(int k=0;k<16;k++){ u64 h[4]; for(int e=0;e<4;e++)h[e]=up(hd[e],k>>e&1?shi:slo,60); u64 v=Dfun(h); if(v>w)w=v; } t-=w; } /* D is convex: its maximum over the box is at a corner */
    i128 st=0; for(int i=-W;i<=W;i++)for(int j=-W;j<=W;j++){ if(!i&&!j)continue; int k=iB(i,j),oc=OCC(i,j),n=0,c=-1; u64 g0=L?G(l.c,l.ax,l.ay,k):1<<24; i128 z=0,hm=0,v[4]; if(!oc&&i*i+j*j==1)for(int e=0;e<4;e++)if(EX[e]==i&&EY[e]==j)c=e;
      for(int e=0;e<4;e++){ int x=i+EX[e],y=j+EY[e]; if(!x&&!y)continue; int fr=!(oc||OCC(x,y)); i128 h=fr?(i128)g0*G(k,x-i,y-j,FAR_)<<12:0; if(h>hm)hm=h; v[e]=mulb(rt(one-h,rlo,rhi),i,j);
        n+=fr; z+=v[e]; }
      i128 zm=mulb(rt(one-hm,rlo,rhi),i,j);
      if(c>=0&&n==3){ i128 pm=mulb(rt(one,rlo,rhi),i,j); z=0; for(int e=0;e<4;e++){ int x=i+EX[e],y=j+EY[e]; if(!x&&!y)continue; i128 a=pm-(i128)tu[c]; z+=a<v[e]?a:v[e]; } zm+=(i128)tl[c]; if(pm<zm)zm=pm; }
      st+=z+zm; }
    if((st<0?-st:st)>>63)return OUT; t+=half2(st);
    i128 ph=(L?(i128)PH[ix(FAR_,l.ax,l.ay,l.c)]*((i128)1<<34):0)-(i128)edges*gh_up; if((ph<0?-ph:ph)>>62)return OUT;
    t+=ph<0?-(i128)up(gl<<36,(u64)-ph,58):(i128)dn(gl<<36,(u64)ph,58); i128 z=divdn(t,gl); if(!L||z<best)best=z; }
  return best; }
/* all inputs must be < 2^63 (signed ones < 2^62 in absolute value); check_links.py tests this before, and beta <= 2^60 */
static u64 rd(void){ unsigned long long v; if(scanf("%llu",&v)!=1||v>>63)exit(4); return v; }
static ll rs(void){ ll v; if(scanf("%lld",&v)!=1||v>=(ll)1<<62||v<=-((ll)1<<62))exit(4); return v; }
int main(void){
  RB=rd();RA=rd();W=rd();BM=rd();N=rd(); f_lo=rd();gh_up=rd();D_up=rs();r2_up=rd();r2_dn=rd();S_up=rd();rlo=rd();rhi=rd();slo=rd();shi=rd();far_lo=rs(); qr_up=rd();qr_dn=rd();ab_up=rd();a_dn=rd();
  if(RB<1||RB>4||RA<1||RA>2||W<RB||W>8||BM<RB+1||BM>14||N<100||N>300||(W+1)*(W+1)<=2*RB*RB||BM*BM<=8*RB*RB)return 2;
  nb=(2*RB+1)*(2*RB+1)+1; na=(2*RA+1)*(2*RA+1); FAR_=nb-1; RG=N+W+4; size_t S=2*RG+1; bU=calloc(S*S,8);bD=calloc(S*S,8);IU=calloc((size_t)(N+1)*(N+1),8);GT=calloc((size_t)nb*na*nb,8);PH=calloc((size_t)nb*na*nb,8);
  X=calloc(1+na*nb,sizeof*X); int nc=2*(2*W+1)*(2*W+1); tm=calloc(nc*4,sizeof*tm); cen=calloc(nc+1,sizeof(int)); unit=calloc(nc+1,sizeof(int)); if(!bU||!bD||!IU||!GT||!PH||!X||!tm||!cen||!unit)return 3;
  for(int i=0;i<=RG;i++)for(int j=0;j<=i;j++){ u64 u=rd(),d=rd(); for(int s=0;s<8;s++){ int x=s&1?-i:i,y=s&2?-j:j; if(s&4){int t=x;x=y;y=t;} BU(x,y)=u; BD(x,y)=d; } }
  for(int i=1;i<=N;i++)for(int j=0;j<=i;j++)IU[i*(N+1)+j]=rd();
  for(int i=0;i<nb*na*nb;i++){ GT[i]=rd(); if(!GT[i]||GT[i]>(1<<24))return 5; } for(int i=0;i<nb*na*nb;i++){ PH[i]=rs(); if(llabs(PH[i])>(1<<28))return 5; }
  nX=1; X[0]=(Ctx){0,0,0,0,FAR_}; for(int i=-RA;i<=RA;i++)for(int j=-RA;j<=RA;j++)if(i||j)for(int c=0;c<nb;c++){ int x=0,y=0; if(c!=FAR_){x=c/(2*RB+1)-RB;y=c%(2*RB+1)-RB;if((!x&&!y)||(x==-i&&y==-j))continue;} X[nX++]=(Ctx){i,j,x,y,c}; }
  u128 Sw=0; for(int i=-W;i<=W;i++)for(int j=-W;j<=W;j++)if(i||j)Sw+=(u128)(abs(i)+abs(j)==1?4:5)*BD(i,j); /* twice the window part of S */
  strand(S_up>Sw/2?S_up-Sw/2:0);
  for(int i=1;i<=BM;i++)for(int j=0;j<=i;j++)pairs(i,j);
  for(int i=BM+1;i<=N;i++)for(int j=0;j<=i;j++){ i128 s=(i128)dn(BD(i,j),2*f_lo,58); for(int e=0;e<4;e++)s-=2*(i128)BU(i+EX[e],j+EY[e]); s-=up(r2_up,IU[i*(N+1)+j],60);
    rec(2,s+side(i,j,0)+side(i,j,1),0,(double)BD(i,j),i,j); }
  rec(3,(i128)far_lo*4+2*sidefar(),0,(double)((u64)1<<60),N+1,0);
  for(int k=0;k<4;k++)printf("%d %d %lld %.6e %d %d\n",k,bad[k],cnt[k],wst[k],wx[k],wy[k]); printf("4 %d %lld %.6e 0 0\n5 %d 1 0 0 0\n",badh,cnth,wh,ovf); return 0; }
