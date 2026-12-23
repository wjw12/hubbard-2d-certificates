/* Floating-point search for a link certificate (beta, G, phi) of Theorem 1: iteration of (C1), (C2) as equalities.  Nothing here has to be trusted; check.py decides.
   compile:  gcc -O3 -march=native -ffast-math -o search_links search_links.c -lm
   usage:    ./search_links u C R0 Rs steps in.bin out.bin damping margin inflation Q sweeps
     u = U/2;  C: tail constant;  R0: size of the table;  Rs: range of the sums;  in.bin: start values (a file that does not exist: default start);
     damping: step size for G;  margin: wanted slack of (C1);  inflation: beta is multiplied by 1+inflation in each step;  sweeps: extra sweeps for beta per step
   output every 5 steps: D = right end of (C2) for the empty context, the minimum over the contexts, the smallest slack of (C1), the largest changes of beta and G.
   The runs that gave cert_c.json are listed in log.md.  One step takes about 10 seconds. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#ifndef RB
#define RB 3
#endif
#ifndef RA
#define RA 1
#endif
#ifndef WW
#define WW 4
#endif
#ifndef W
#define W WW
#endif
#ifndef BM
#define BM 9     // all pairs of contexts for |B|_inf<=BM
#endif
#define NB ((2*RB+1)*(2*RB+1)+1)
#define FARB (NB-1)
#define NA ((2*RA+1)*(2*RA+1))
#define NC (1+NA*NB)
#define RX 160
#define S2 1.4142135623730951
typedef double T;
static T G[NB][NA][NB],P[NB][NA][NB]; // P=phi(Bl,A,Br)
static T bt[2*RX+1][2*RX+1]; static int R0; static T C;
static T hn[2][9]; // hop numerators by side and direction (3*(dx+1)+dy+1)
#define HD(x,y) (3*((x)+1)+(y)+1)
static T ue,gam; // u+tau, tau/4
static const int E4[4][2]={{1,0},{-1,0},{0,1},{0,-1}};
static inline T f2(T x){return x/(1+2*x);}
// extra cost at the end x of a strand, l[e]=hop numerators for the directions of E4 (0 = not available), base = numerator of the configuration
static T q2=0; // Q
static T delta(const T*h){ if(q2==0)return 0; T v[4],s=0; for(int e=0;e<4;e++){v[e]=h[HD(E4[e][0],E4[e][1])]; if(!(v[e]>0))return 0; s+=v[e];}
  T a=fabs(v[0]+v[1]-v[2]-v[3]),b=fabs(v[0]+v[2]-v[1]-v[3]),c=fabs(v[0]+v[3]-v[1]-v[2]),mu=(s+a+b+c-fmin(a,fmin(b,c)))/3,d=mu*(f2(q2)-f2(-q2/2))-s*f2(q2); return d>0?d:0; }
// twice the star cost; t = Q*(hop numerator)/sqrt2
static inline T star3(const T*w,int nl,T t){ T sm=0,mx=0; if(nl!=3||q2==0){ for(int i=0;i<nl;i++){sm+=w[i];mx=fmax(mx,w[i]);} return sm+mx; } for(int i=0;i<3;i++){T z=fmax(w[i],t);sm+=z;mx=fmax(mx,z);} return sm+mx-t; }
static T qr[RX*2+1][RX*2+1]; // min over neighbours of beta(B+g)/beta(B)
#define QR(x,y) qr[(x)+RX][(y)+RX]
static inline int iB(int i,int j){return (abs(i)<=RB&&abs(j)<=RB)?(i+RB)*(2*RB+1)+j+RB:FARB;}
static inline int iA(int i,int j){return (abs(i)<=RA&&abs(j)<=RA)?(i+RA)*(2*RA+1)+j+RA:-1;}
static inline T be(int i,int j){return bt[i+RX][j+RX];}
static inline T Gx(int bl,int ai,int aj,int br){int a=iA(ai,aj); return a<0?1.0:G[bl][a][br];}
static int cA[NC][2],cB[NC][2],cb[NC]; // contexts: 0 none; A, B (far flag cb=FARB)
static int ncx;
static void mkctx(void){ ncx=1; for(int i=-RA;i<=RA;i++)for(int j=-RA;j<=RA;j++){ if(!i&&!j)continue;
  for(int b=0;b<NB;b++){ int p=0,q=0; if(b!=FARB){p=b/(2*RB+1)-RB;q=b%(2*RB+1)-RB; if(!p&&!q)continue; if(p==-i&&q==-j)continue;}
   cA[ncx][0]=i;cA[ncx][1]=j;cB[ncx][0]=p;cB[ncx][1]=q;cb[ncx]=b;ncx++; } } }
#define LG 20
#define GD (2*LG+1)
typedef struct{int a0,a1,b0,b1;int ip,ipp;T w;int cen;int k0;}Term;
static Term tm[200000]; static int ntm;
static T IT1(int B0,int B1,int Rs,int win,int side){ // T1 star sums; win: only centres |c|_inf<=W ; side 0,1 or 2 both
  T tot=0; for(int s=0;s<2;s++){ if(side!=2&&side!=s)continue; int R=win?W:Rs; for(int i=-R;i<=R;i++)for(int j=-R;j<=R;j++){ if(!i&&!j)continue; if(i==B0&&j==B1)continue; T sm=0,mx=0; int rc=i*i+j*j;
     for(int e=0;e<4;e++){ int l0=i+E4[e][0],l1=j+E4[e][1]; if((!l0&&!l1)||(l0==B0&&l1==B1))continue; int d=(l0-B0)*(l0-B0)+(l1-B1)*(l1-B1);
        if(s==1? !(rc<=d): !(d>rc))continue; if(abs(l0-B0)>RX||abs(l1-B1)>RX)continue; T v=be(l0-B0,l1-B1); sm+=v; if(v>mx)mx=v; }
     tot+=.5*(sm+mx)*be(i,j);} } return tot; }
// for s==0 use mirrored geometry: centre b=d-c.. by inversion symmetry same formula with strict class
static void setT(int B0,int B1){ // insertion terms in the window; h=0,d=B
  ntm=0; for(int s=0;s<2;s++)for(int i=-W;i<=W;i++)for(int j=-W;j<=W;j++){ if(!i&&!j)continue; int rc=i*i+j*j; int c0,c1; if(s==1){c0=i;c1=j;}else{c0=B0+i;c1=B1+j;}
    if((!c0&&!c1)||(c0==B0&&c1==B1))continue;
    for(int e=0;e<4;e++){ int l0=c0+E4[e][0],l1=c1+E4[e][1]; if((!l0&&!l1)||(l0==B0&&l1==B1))continue; int a0,a1,b0,b1;
      if(s==1){a0=c0;a1=c1;b0=l0;b1=l1; int d=(b0-B0)*(b0-B0)+(b1-B1)*(b1-B1); if(!(rc<=d))continue;}
      else{b0=c0;b1=c1;a0=l0;a1=l1; if(!(a0*a0+a1*a1>rc))continue;}
      Term*t=&tm[ntm++]; t->a0=a0;t->a1=a1;t->b0=b0;t->b1=b1;t->ip=iB(a0,a1);t->ipp=iB(B0-b0,B1-b1); t->w=be(a0,a1)*be(B0-b0,B1-b1)*Gx(t->ip,b0-a0,b1-a1,t->ipp); t->cen=s*10000+(i+W)*100+j+W; } } }
static T hopE(int B0,int B1,int L,int R,int*ok,T*diag,T*numh){ for(int i=0;i<9;i++)hn[0][i]=hn[1][i]=0; // hops and removal, returns num/base for hops, checks validity
  int v[6][2],n=0; v[n][0]=0;v[n++][1]=0; v[n][0]=B0;v[n++][1]=B1; int A0=0,A1=0,bl=FARB,Q0=0,Q1=0,br=FARB;
  if(L){A0=cA[L][0];A1=cA[L][1];bl=cb[L]; v[n][0]=-A0;v[n++][1]=-A1; if(bl!=FARB){v[n][0]=-A0-cB[L][0];v[n++][1]=-A1-cB[L][1];}}
  if(R){Q0=cA[R][0];Q1=cA[R][1];br=cb[R]; v[n][0]=B0+Q0;v[n++][1]=B1+Q1; if(br!=FARB){v[n][0]=B0+Q0+cB[R][0];v[n++][1]=B1+Q1+cB[R][1];}}
  *ok=1; for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(v[i][0]==v[j][0]&&v[i][1]==v[j][1]){*ok=0;return 0;}
  int b=iB(B0,B1); T gl=L?Gx(bl,A0,A1,b):1,gr=R?Gx(b,Q0,Q1,br):1,base=be(B0,B1)*gl*gr,num=0; int edges=0; T dg=2*ue;
  for(int e=0;e<4;e++){ int x=E4[e][0],y=E4[e][1],k,hit=0; for(k=0;k<n;k++)if(v[k][0]==x&&v[k][1]==y)hit=1;
    if(hit)edges++; else{ int p=B0-x,q=B1-y,ib=iB(p,q); T z=be(p,q)*(L?Gx(bl,A0+x,A1+y,ib):1)*(R?Gx(ib,Q0,Q1,br):1); num+=z; hn[1][HD(x,y)]=z; }
    hit=0; for(k=0;k<n;k++)if(v[k][0]==B0+x&&v[k][1]==B1+y)hit=1;
    if(hit)edges++; else{ int p=B0+x,q=B1+y,ib=iB(p,q); T z=be(p,q)*(L?Gx(bl,A0,A1,ib):1)*(R?Gx(ib,Q0-x,Q1-y,br):1); num+=z; hn[0][HD(x,y)]=z; } }
  if(abs(B0)+abs(B1)==1) num+=S2*((L&&R)?Gx(bl,A0+B0+Q0,A1+B1+Q1,br):1);
  dg-=.5*gam*edges; *diag=dg; *numh=num; return base; }
static T rat; 
static T Ectx(int B0,int B1,int L,int R,T Iout,int*ok){ T dg,num,base=hopE(B0,B1,L,R,ok,&dg,&num); if(!*ok)return 0;
  int v[4][2],n=0,bl=FARB,br=FARB,al=-1,ar=-1; if(L){bl=cb[L];al=iA(cA[L][0],cA[L][1]);v[n][0]=-cA[L][0];v[n++][1]=-cA[L][1]; if(bl!=FARB){v[n][0]=-cA[L][0]-cB[L][0];v[n++][1]=-cA[L][1]-cB[L][1];}}
  if(R){br=cb[R];ar=iA(cA[R][0],cA[R][1]);v[n][0]=B0+cA[R][0];v[n++][1]=B1+cA[R][1]; if(br!=FARB){v[n][0]=B0+cA[R][0]+cB[R][0];v[n++][1]=B1+cA[R][1]+cB[R][1];}}
  T tot=0; int i=0; T dl=delta(hn[1])+delta(hn[0]); while(i<ntm){ int c=tm[i].cen; T sm=0,mx=0,uh=0,wl[4]; int nl=0,un=0; { int s=c/10000,ci=(c%10000)/100-W,cj=c%100-W; if(abs(ci)+abs(cj)==1){ un=1; uh=hn[s][HD(ci,cj)]*q2/S2*(s==1?QR(B0-ci,B1-cj):QR(B0+ci,B1+cj)); if(s==0){ int c0=B0+ci,c1=B1+cj; for(int e=0;e<4;e++){ int a0=c0+E4[e][0],a1=c1+E4[e][1]; if((!a0&&!a1)||(a0==B0&&a1==B1)||a0*a0+a1*a1>1)continue; int k,h=0; for(k=0;k<n;k++)h|=a0==v[k][0]&&a1==v[k][1]; if(!h)wl[nl++]=0; } } } }
      for(;i<ntm&&tm[i].cen==c;i++){ Term*t=&tm[i]; int k,h=0; for(k=0;k<n;k++)h|=(t->a0==v[k][0]&&t->a1==v[k][1])||(t->b0==v[k][0]&&t->b1==v[k][1]); if(h)continue;
      T w=t->w; if(L)w*=G[bl][al][t->ip]; if(R)w*=G[t->ipp][ar][br]; if(un)wl[nl++]=w; else{ sm+=w; if(w>mx)mx=w; } } if(un)sm=star3(wl,nl,uh);
      tot+=.5*(sm+mx); }
  T K=(L?G[bl][al][FARB]:1)*(R?G[FARB][ar][br]:1); num+=S2*(tot+K*Iout)+dl; rat=num/base/dg; return dg-num/base; }
// strand: x at 0, right context R, insertion before x
static T S1(int Rs){ T s=0; for(int i=-Rs;i<=Rs;i++)for(int j=-Rs;j<=Rs;j++){ if(!i&&!j)continue; int n=(abs(i)+abs(j)==1)?3:4; s+=be(i,j)*.5*(n+1);} return s; }
static T e1(int R,T Sout,int*ok){ int v[3][2],n=0,br=FARB; int Q0=0,Q1=0; v[n][0]=0;v[n++][1]=0; if(R){Q0=cA[R][0];Q1=cA[R][1];br=cb[R];v[n][0]=Q0;v[n++][1]=Q1; if(br!=FARB){v[n][0]=Q0+cB[R][0];v[n++][1]=Q1+cB[R][1];}}
  *ok=1; for(int i=0;i<9;i++)hn[1][i]=0; T base=R?Gx(FARB,Q0,Q1,br):1,num=0,dg=ue; for(int e=0;e<4;e++){int x=E4[e][0],y=E4[e][1],h=0; for(int k=0;k<n;k++)h|=v[k][0]==x&&v[k][1]==y; if(h)dg-=.5*gam; else{ T z=R?Gx(FARB,Q0-x,Q1-y,br):1; num+=z; hn[1][HD(x,y)]=z;} }
  T tot=0; for(int i=-W;i<=W;i++)for(int j=-W;j<=W;j++){ int h=0; for(int k=0;k<n;k++)h|=v[k][0]==i&&v[k][1]==j; if(h)continue; T sm=0,mx=0; int ib=iB(-i,-j); T w0=be(i,j)*(R?Gx(ib,Q0,Q1,br):1); int nl=0; T wl[4]; T uh=abs(i)+abs(j)==1?hn[1][HD(i,j)]*q2/S2:0; int un=abs(i)+abs(j)==1;
    for(int e=0;e<4;e++){int a0=i+E4[e][0],a1=j+E4[e][1],hh=0; for(int k=0;k<n;k++)hh|=v[k][0]==a0&&v[k][1]==a1; if(hh)continue; T w=w0*Gx(FARB,i-a0,j-a1,ib); if(un)wl[nl++]=w; else{ sm+=w; if(w>mx)mx=w;} } if(un){sm=star3(wl,nl,uh);mx=0;} tot+=.5*(sm+mx);}
  num+=S2*(tot+Sout*base)+delta(hn[1]); return dg-num/base; }
static void setb(int i,int j,T v){ int s[2]={1,-1}; for(int a=0;a<2;a++)for(int b=0;b<2;b++){bt[s[a]*i+RX][s[b]*j+RX]=v;bt[s[a]*j+RX][s[b]*i+RX]=v;} }
static void sym(int g,int*x,int*y){ int p=*x,q=*y; if(g&4){int t=p;p=q;q=t;} if(g&1)p=-p; if(g&2)q=-q; *x=p;*y=q; }
static T sl[NB][NA][NB]; // s_B[(A,B')]
static void lowfar(int L,T w){ for(int g=0;g<8;g++){int x=cA[L][0],y=cA[L][1],p=cB[L][0],q=cB[L][1]; sym(g,&x,&y);sym(g,&p,&q); T*z=&sl[FARB][iA(x,y)][iB(p,q)]; if(w<*z)*z=w;} }
static T cn[2]; static int bigL[2];
// far pair: for both class rules k=1 (|a|<=|d-b|) and k=0 (strict): c_k(L) = plain minus context; condition c_k(L)-c_k(none)>=0
static T corrmin(int B0,int B1){ T worst=0; T b=be(B0,B1);
  for(int k=1;k>=0;k--)for(int L=0;L<ncx;L++){ int A0=L?cA[L][0]:0,A1=L?cA[L][1]:0,bl=L?cb[L]:FARB,al=L?iA(A0,A1):0; int v[4][2],n=0; v[n][0]=0;v[n++][1]=0; if(L){v[n][0]=-A0;v[n++][1]=-A1;} if(bl!=FARB){v[n][0]=-A0-cB[L][0];v[n++][1]=-A1-cB[L][1];}
    int bad=0; for(int q=1;q<n;q++)bad|=v[q][0]==B0&&v[q][1]==B1; if(bad)continue;
    T gl=L?G[bl][al][FARB]:1,c=0; for(int e=0;e<4;e++){int x=E4[e][0],y=E4[e][1],h=0; T r=be(B0-x,B1-y)/b; for(int q=0;q<n;q++)h|=v[q][0]==x&&v[q][1]==y; c+=r; hn[1][HD(x,y)]=0; if(h)c-=.5*gam; else{ T z=r*(L?Gx(bl,A0+x,A1+y,iB(B0-x,B1-y)):1)/gl; c-=z; hn[1][HD(x,y)]=z;} }
    c-=delta(hn[1]); T t1=0,tc=0; for(int i=-W;i<=W;i++)for(int j=-W;j<=W;j++){ if(!i&&!j)continue; int rc=i*i+j*j,ex=0; for(int q=1;q<n;q++)ex|=v[q][0]==i&&v[q][1]==j; T s1=0,m1=0,s2=0,m2=0; int ip=iB(i,j); T uh=rc==1?hn[1][HD(i,j)]*q2/S2*QR(B0-i,B1-j):0; int nl=0; T wl[4]; T w0=be(i,j)/b, g0=(L?G[bl][al][ip]:1)/gl;
      for(int e=0;e<4;e++){int l0=i+E4[e][0],l1=j+E4[e][1]; if(!l0&&!l1)continue; int d=(l0-B0)*(l0-B0)+(l1-B1)*(l1-B1); if(k?rc>d:rc>=d)continue; T w=w0*be(l0-B0,l1-B1); s1+=w; if(w>m1)m1=w; if(ex)continue; int h=0; for(int q=1;q<n;q++)h|=v[q][0]==l0&&v[q][1]==l1; if(h)continue; w*=g0*Gx(ip,l0-i,l1-j,FARB); if(rc==1)wl[nl++]=w; else{ s2+=w; if(w>m2)m2=w;} }
      if(rc==1){s2=star3(wl,nl,uh);m2=0;}
      t1+=.5*(s1+m1); tc+=.5*(s2+m2);} c+=S2*(t1-tc); if(!L){cn[k]=c;continue;} c-=cn[k]; if(bl!=FARB)lowfar(L,c); c+=P[FARB][al][bl]; if(c<worst){worst=c;bigL[k]=L;} } return worst; }
static T Em[NC][NC];
int main(int ac,char**av){ 
  if(ac!=13){printf("see the head of the source file\n");return 2;}
  T u=atof(av[1]); C=atof(av[2]); R0=atoi(av[3]); int Rs=atoi(av[4]),it=atoi(av[5]); T kap=atof(av[8]),marg=atof(av[9]),infl=1+atof(av[10]); q2=atof(av[11]); int inner=atoi(av[12]); static T c0s[RX+1][RX+1]; mkctx();
  T h=2*u+sqrt(6.),tau=(sqrt(h*h+16)-h)/2; ue=u+tau; gam=tau/4;
  for(int a=0;a<NB;a++)for(int b=0;b<NA;b++)for(int c=0;c<NB;c++){G[a][b][c]=1;P[a][b][c]=0;}
  for(int i=-RX;i<=RX;i++)for(int j=-RX;j<=RX;j++){T r=i*i+j*j; bt[i+RX][j+RX]=r?C/(r*r):0; if(abs(i)<=R0&&abs(j)<=R0&&r) bt[i+RX][j+RX]=.1*exp(-1.3*(sqrt(r)-1))+C/(r*r+20*C);}
  FILE*f=fopen(av[6],"rb"); if(f){ int r0,rb,ra; T c0; if(fread(&r0,4,1,f)&&fread(&c0,8,1,f)){ for(int i=0;i<=r0;i++)for(int j=0;j<=r0;j++){T v; if(fread(&v,8,1,f)&&i<=R0&&j<=R0&&i+j)setb(i,j,v);} if(fread(&rb,4,1,f)&&fread(&ra,4,1,f)&&rb==RB&&ra==RA){ if(!fread(G,sizeof G,1,f)||!fread(P,sizeof P,1,f))printf("short\n"); } } fclose(f);}
  T D=0; for(int t=0;t<it;t++){ int ok; for(int i=-RX+1;i<RX;i++)for(int j=-RX+1;j<RX;j++)if(i||j){T m=1e9; for(int e=0;e<4;e++){int x=i+E4[e][0],y=j+E4[e][1]; if(x||y)m=fmin(m,be(x,y));} QR(i,j)=m/be(i,j);} T Sall=S1(Rs),Sw=S1(W),Sout=Sall-Sw; T far4=0; for(int k=Rs+1;k<4000;k++)far4+=8.*k*C/pow(k,4)*1.0; Sout+=2.5*far4; D=e1(0,Sout,&ok);
    for(int a=0;a<NB;a++)for(int b=0;b<NA;b++)for(int c=0;c<NB;c++)sl[a][b][c]=0;
    T mD=1e9; for(int R=1;R<ncx;R++){ T e=e1(R,Sout,&ok); int a=iA(cA[R][0],cA[R][1]); if(cb[R]!=FARB){  sl[FARB][a][cb[R]]=e-D;} T w=e+P[FARB][a][cb[R]]; if(w<mD)mD=w; }
    T mE=1e9; int wB0=0,wB1=0,wL=0,wR=0; static T nb[RX+1][RX+1]; T db=0;
    for(int i=1;i<=R0;i++)for(int j=0;j<=i;j++){ T I=IT1(i,j,Rs,0,2),Iw=IT1(i,j,Rs,1,2),Io=I-Iw; if(Io<0)Io=0; T fac;
      if(i<=BM){ setT(i,j); int nn=ncx; fac=0; T mloc=1e9; int lr=i<=RB; 
        for(int L=0;L<nn;L++)for(int R=0;R<=L;R++){ T e=Ectx(i,j,L,R,Io,&ok); if(!ok){Em[L][R]=Em[R][L]=1e9;continue;} T r0=rat; Em[L][R]=Em[R][L]=e; int b=iB(i,j); T pL=L?P[b][iA(cA[L][0],cA[L][1])][cb[L]]:0,pR=R?P[b][iA(cA[R][0],cA[R][1])][cb[R]]:0; T w=e+pL+pR; if(w<mE&&(t==it-1||1)){mE=w;wB0=i;wB1=j;wL=L;wR=R;} if(w<mloc)mloc=w; if(!L&&!R){fac=r0; T pn=0; for(int q=0;q<4;q++)pn+=2*be(i+E4[q][0],j+E4[q][1]); pn+=(i+j==1?S2:0)+S2*I; c0s[i][j]=r0*be(i,j)/pn; } if(!lr){ if(L&&cb[L]!=FARB)lowfar(L,e+pR); if(R&&cb[R]!=FARB)lowfar(R,e+pL);} }
        if(lr){ int b=iB(i,j); for(int R=1;R<nn;R++){ T m=1e9; for(int L=0;L<nn;L++){ if(Em[L][R]>1e8)continue; T w=Em[L][R]+(L?P[b][iA(cA[L][0],cA[L][1])][cb[L]]:0); if(w<m)m=w; }
             for(int g=0;g<8;g++){int x=cA[R][0],y=cA[R][1],p=cB[R][0],q=cB[R][1],bi=i,bj=j; sym(g,&x,&y);sym(g,&p,&q);sym(g,&bi,&bj); sl[iB(bi,bj)][iA(x,y)][cb[R]==FARB?FARB:iB(p,q)]=m<1e8?m:0; } } } }
      else{ T num=0,b=be(i,j); for(int e=0;e<4;e++)num+=2*be(i+E4[e][0],j+E4[e][1]); num+=S2*I; T c=corrmin(i,j); T c0=cn[0]+cn[1]; fac=(num/b-c0)/(2*ue); c0s[i][j]=c0; T w=2*ue-num/b+c0+2*c; if(w<mE){mE=w;wB0=i;wB1=j;wL=wR=bigL[1];} }
      nb[i][j]=be(i,j)*fac*infl; db=fmax(db,fabs(fac-1)); }
    for(int i=1;i<=R0;i++)for(int j=0;j<=i;j++)setb(i,j,nb[i][j]);
    for(int in=0;in<inner;in++){ for(int i=1;i<=R0;i++)for(int j=0;j<=i;j++){ T b=be(i,j),num=0; for(int e=0;e<4;e++)num+=2*be(i+E4[e][0],j+E4[e][1]); num+=S2*IT1(i,j,Rs,0,2); if(i+j==1)num+=S2; T z=b+(i<=3?1.0:1.5)*((i<=BM?c0s[i][j]*num:(num-b*c0s[i][j])/(2*ue))*infl-b); if(z<.3*b)z=.3*b; setb(i,j,z); } }
    T dg=0; static T ng[NB][NA][NB],np[NB][NA][NB]; for(int a=0;a<NB;a++)for(int b=0;b<NA;b++)for(int c=0;c<NB;c++){ int l0=a/(2*RB+1)-RB,l1=a%(2*RB+1)-RB,r0=c/(2*RB+1)-RB,r1=c%(2*RB+1)-RB,a0=b/(2*RA+1)-RA,a1=b%(2*RA+1)-RA; ng[a][b][c]=1;np[a][b][c]=0;
        if(!a0&&!a1)continue; if(a==FARB&&c==FARB)continue; if(a!=FARB&&!l0&&!l1)continue; if(c!=FARB&&!r0&&!r1)continue;
        if(a!=FARB&&l0==-a0&&l1==-a1)continue; if(c!=FARB&&r0==-a0&&r1==-a1)continue; if(a!=FARB&&c!=FARB&&l0+a0+r0==0&&l1+a1+r1==0)continue;
        T sL=sl[a][b][c],sR=sl[c][b][a]; T f=1-kap*(sL+sR-2*marg)/(4*ue); if(f<.3)f=.3; if(f>2)f=2; T g=G[a][b][c]*f; if(g>1)g=1; dg=fmax(dg,fabs(g-G[a][b][c])); ng[a][b][c]=g; np[a][b][c]=.5*(sR-sL); }
    memcpy(G,ng,sizeof G); for(int a=0;a<NB;a++)for(int b=0;b<NA;b++)for(int c=0;c<NB;c++)P[a][b][c]=.5*P[a][b][c]+.5*np[a][b][c];
    if(t%5==4||t==it-1||!(db<1)){ T gm=1; for(int a=0;a<NB;a++)for(int b=0;b<NA;b++)for(int c=0;c<NB;c++)gm=fmin(gm,G[a][b][c]); printf("it %d D %.5f minctxD %.5f minE %.5f at B(%d,%d) L A%d,%d B%d,%d,%d R A%d,%d B%d,%d,%d db %.2e dg %.2e b10 %.4f edge %.3e tail %.3e Gmin %.3f\n",t,D,mD,mE,wB0,wB1,cA[wL][0],cA[wL][1],cb[wL]==FARB,cB[wL][0],cB[wL][1],cA[wR][0],cA[wR][1],cb[wR]==FARB,cB[wR][0],cB[wR][1],db,dg,be(1,0),be(R0,0),C/pow(R0,4),gm); fflush(stdout);} 
    if(!(be(1,0)<1)){printf("diverged\n");return 1;} }
  f=fopen(av[7],"wb"); int rb=RB,ra=RA; fwrite(&R0,4,1,f);fwrite(&C,8,1,f); for(int i=0;i<=R0;i++)for(int j=0;j<=R0;j++){T v=be(i,j);fwrite(&v,8,1,f);} fwrite(&rb,4,1,f);fwrite(&ra,4,1,f);fwrite(G,sizeof G,1,f);fwrite(P,sizeof P,1,f); fclose(f); return 0; }
