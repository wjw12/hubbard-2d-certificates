#include <cstdio>
#include <vector>
#include <algorithm>
#include <unordered_map>
#include <cstdint>
#include <cstring>
#include <map>
using namespace std;
struct Op{int8_t t,s,x,y;}; typedef vector<Op> Mon; struct Term{int c;Mon m;}; typedef vector<Term> Poly;
static inline int key(const Op&o){return (o.t<<20)|((o.x+64)<<12)|((o.y+64)<<4)|o.s;}
static const int G[8][4]={{1,0,0,1},{-1,0,0,1},{1,0,0,-1},{-1,0,0,-1},{0,1,1,0},{0,-1,1,0},{0,1,-1,0},{0,-1,-1,0}};
static inline int B1(int g){return g<4?1:-1;}
static inline Op act(int g,Op o){int x=o.x,y=o.y;o.x=G[g][0]*x+G[g][1]*y;o.y=G[g][2]*x+G[g][3]*y;return o;}
struct K{uint64_t w[7];bool operator==(const K&o)const{return !memcmp(w,o.w,sizeof w);}};
struct HK{size_t operator()(const K&k)const{uint64_t h=1469598103934665603ull;for(int i=0;i<7;i++){h^=k.w[i];h*=1099511628211ull;h^=h>>29;}return h;}};
static K pack(const Op*m,int n){K k;memset(&k,0,sizeof k);uint8_t b[56]={0};b[0]=n;for(int i=0;i<n;i++){b[1+3*i]=(m[i].t<<1|m[i].s)+1;b[2+3*i]=m[i].x+64;b[3+3*i]=m[i].y+64;}memcpy(k.w,b,56);return k;}
static int sortm(Op*m,int n){int s=1;for(int i=1;i<n;i++)for(int j=i;j>0&&key(m[j])<key(m[j-1]);j--){swap(m[j],m[j-1]);s=-s;}
  for(int i=1;i<n;i++)if(key(m[i])==key(m[i-1]))return 0;return s;}
static void shift(Op*m,int n){int a=99,b=99;for(int i=0;i<n;i++){a=min<int>(a,m[i].x);b=min<int>(b,m[i].y);}for(int i=0;i<n;i++){m[i].x-=a;m[i].y-=b;}}
unordered_map<K,pair<int,int>,HK> cache; unordered_map<K,int,HK> ids; vector<Mon> mons;
static pair<int,int> canon(const Op*mm,int n){    // sorted input; (id,sign), sign 0 if the expectation vanishes
  Op m[18];copy(mm,mm+n,m);shift(m,n);K k0=pack(m,n);auto it=cache.find(k0);if(it!=cache.end())return it->second;
  int q=0;for(int i=0;i<n;i++)q+=1-2*m[i].t; int od=(abs(q)/2)&1;
  Op best[18];int bs=0;bool zero=false,have=false;int kb[18],kk[18];
  for(int hc=0;hc<2;hc++)for(int g=0;g<8;g++)for(int f=0;f<2;f++){
    Op r[18];for(int i=0;i<n;i++){r[i]=hc?m[n-1-i]:m[i];if(hc)r[i].t^=1;r[i]=act(g,r[i]);r[i].s^=f;} shift(r,n);int s=sortm(r,n);
    if(od){if(f)s=-s;s*=B1(g);}
    for(int i=0;i<n;i++)kk[i]=key(r[i]);
    if(!have||lexicographical_compare(kk,kk+n,kb,kb+n)){copy(r,r+n,best);copy(kk,kk+n,kb);bs=s;zero=false;have=true;}else if(equal(kk,kk+n,kb)&&s!=bs)zero=true;}
  if(n==0)bs=1;
  pair<int,int> r;if(zero)r={-1,0};else{K kq=pack(best,n);auto f=ids.find(kq);int id;if(f==ids.end()){id=mons.size();ids[kq]=id;mons.push_back(Mon(best,best+n));}else id=f->second;r={id,bs};}
  if(cache.size()>8000000)cache.clear(); cache[k0]=r;return r;}
typedef map<int,long> Out;
// product of two normal ordered monomials, Wick contraction of annihilators of a with creators of b
static void mul(const Mon&a,const Mon&b,long c,Out&out){
  int ka=0,kb=0;while(ka<(int)a.size()&&a[ka].t==0)ka++;while(kb<(int)b.size()&&b[kb].t==0)kb++;int la=a.size()-ka,lb=b.size()-kb;
  int pa[8],pb[8],nc=0;for(int i=0;i<la;i++)for(int j=0;j<kb;j++){const Op&x=a[ka+i],&y=b[j];if(x.s==y.s&&x.x==y.x&&x.y==y.y){pa[nc]=i;pb[nc++]=j;}}
  for(int mask=0;mask<1<<nc;mask++){int ca=0,cb=0,sq[16],p=0;for(int k=0;k<nc;k++)if(mask>>k&1){ca|=1<<pa[k];cb|=1<<pb[k];sq[p++]=pa[k];sq[p++]=la+pb[k];}
    Op m[18];int n=0;for(int i=0;i<ka;i++)m[n++]=a[i];for(int j=0;j<kb;j++)if(!(cb>>j&1)){sq[p++]=la+j;m[n++]=b[j];}
    for(int i=0;i<la;i++)if(!(ca>>i&1)){sq[p++]=i;m[n++]=a[ka+i];} for(int j=0;j<lb;j++)m[n++]=b[kb+j];
    int s=1;for(int i=0;i<p;i++)for(int j=0;j<i;j++)if(sq[j]>sq[i])s=-s;
    s*=sortm(m,n);if(!s)continue;auto r=canon(m,n);if(r.second)out[r.first]+=c*s*r.second;}}
static Mon adj(const Mon&m){Mon r(m.rbegin(),m.rend());for(auto&o:r)o.t^=1;return r;}
static Mon rot(int g,const Mon&m){Mon r=m;for(auto&o:r)o=act(g,o);return r;}
static bool readp(Poly&p){int nt;if(scanf("%d",&nt)!=1)return false;p.resize(nt);for(auto&t:p){int k;if(scanf("%d %d",&t.c,&k)!=2)return false;t.m.resize(k);for(auto&o:t.m){int a,s,x,y;if(scanf("%d %d %d %d",&a,&s,&x,&y)!=4)return false;o={(int8_t)a,(int8_t)s,(int8_t)x,(int8_t)y};}}return true;}
// stdin: number of sectors; per sector: kind ntypes; per type: poly O, for kind 1 also poly [H,O]; number of entries; entries a b rx ry.
// output rows (row,id,coef,part): kind 0: w(O_a^+ T_r O_b).  kind 1, part 0: w(O_a^+ T_r [H,O_b]) + w([H,O_a]^+ T_r O_b); part 1: w(O_a^+ T_r O_b)
int main(int argc,char**argv){int nb;if(scanf("%d",&nb)!=1)return 1;FILE*f=fopen(argv[1],"wb");canon(nullptr,0);int row=0;
  for(int b=0;b<nb;b++){int kind,n;if(scanf("%d %d",&kind,&n)!=2)return 1;vector<Poly> O(n),P(n);for(int i=0;i<n;i++){if(!readp(O[i]))return 1;if(kind&&!readp(P[i]))return 1;}
    int ne;if(scanf("%d",&ne)!=1)return 1;vector<int> buf;
    auto prod=[&](const Poly&A,const Poly&B,int x,int y,Out&out){for(auto&ta:A){Mon ma=adj(ta.m);for(auto&tb:B){Mon mb=tb.m;for(auto&o:mb){o.x+=x;o.y+=y;}mul(ma,mb,(long)ta.c*tb.c,out);}}};
    for(int e=0;e<ne;e++,row++){int i,j,x,y;if(scanf("%d %d %d %d",&i,&j,&x,&y)!=4)return 1;Out o0;prod(O[i],O[j],x,y,o0);
      auto emit=[&](Out&o,int part){for(auto&z:o)if(z.second){int r[4]={row,z.first,(int)z.second,part};buf.insert(buf.end(),r,r+4);}};
      if(!kind)emit(o0,0);else{Out o1;prod(O[i],P[j],x,y,o1);prod(P[i],O[j],x,y,o1);emit(o1,0);emit(o0,1);}
      if(buf.size()>20000000){fwrite(buf.data(),4,buf.size(),f);buf.clear();}}
    fwrite(buf.data(),4,buf.size(),f);fprintf(stderr,"sector %d types %d entries %d monomials %zu\n",b,n,ne,mons.size());}
  fclose(f);
  FILE*r=fopen(argv[2],"w");unordered_map<K,int,HK> seen;
  for(size_t i=0;i<mons.size();i++){Mon m=mons[i];int n=m.size();
    for(int p=0;p<n;p++)if((m[p].t==0&&m[p].s==0)||(m[p].t==1&&m[p].s==1)){Mon As=m;As[p].s^=1;if(!sortm(As.data(),n))continue;shift(As.data(),n);K k=pack(As.data(),n);if(seen.count(k))continue;seen[k]=1;
      map<int,int> rel;for(int q=0;q<n;q++){int sg=0;if(As[q].t==0&&As[q].s==1)sg=1;if(As[q].t==1&&As[q].s==0)sg=-1;if(!sg)continue;Mon B=As;B[q].s^=1;int s=sortm(B.data(),n);if(!s)continue;auto c=canon(B.data(),n);if(c.second)rel[c.first]+=sg*s*c.second;}
      for(auto it=rel.begin();it!=rel.end();)if(!it->second)it=rel.erase(it);else ++it;
      if(rel.size()){fprintf(r,"%zu",rel.size());for(auto&e:rel)fprintf(r," %d %d",e.first,e.second);fprintf(r,"\n");}}}
  fclose(r);
  FILE*h=fopen(argv[3],"w");for(auto&m:mons){fprintf(h,"%zu",m.size());for(auto&o:m)fprintf(h," %d %d %d %d",o.t,o.s,o.x,o.y);fprintf(h,"\n");}fclose(h);
  fprintf(stderr,"monomials after SU(2) closure %zu\n",mons.size());}
