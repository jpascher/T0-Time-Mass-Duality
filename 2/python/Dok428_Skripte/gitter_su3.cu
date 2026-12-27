// Reines SU(3), Wilson-Gewicht, viele unabhaengige kleine Gitter zugleich. Misst Mittelwert der Summe Re tr U_P / 3 je Gitter (raum/zeit getrennt).
// Dok. 428, Anhang D, direkter Weg: dx/dbeta = 2 S(6^3 x 3) - S(6^4). Bauen: nvcc -O3 -o gitter_su3 gitter_su3.cu
// Aufruf: ./gitter_su3 Ns Nt nrep ntherm nmeas nor seed beta1 beta2 ...   (Repliken gleichmaessig auf beta verteilt)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
typedef float R; struct C{R x,y;};
#define HD __host__ __device__ inline
HD C operator+(C a,C b){return {a.x+b.x,a.y+b.y};} HD C operator-(C a,C b){return {a.x-b.x,a.y-b.y};}
HD C operator*(C a,C b){return {a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x};} HD C cj(C a){return {a.x,-a.y};} HD C operator*(R s,C a){return {s*a.x,s*a.y};}
struct M{C e[9];};
HD M mul(const M&a,const M&b){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.e[3*i+j]=a.e[3*i]*b.e[j]+a.e[3*i+1]*b.e[3+j]+a.e[3*i+2]*b.e[6+j];return r;}
HD M muld(const M&a,const M&b){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.e[3*i+j]=a.e[3*i]*cj(b.e[3*j])+a.e[3*i+1]*cj(b.e[3*j+1])+a.e[3*i+2]*cj(b.e[3*j+2]);return r;} // a b^+
HD M dmul(const M&a,const M&b){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.e[3*i+j]=cj(a.e[i])*b.e[j]+cj(a.e[3+i])*b.e[3+j]+cj(a.e[6+i])*b.e[6+j];return r;} // a^+ b
HD void add(M&a,const M&b){for(int i=0;i<9;i++)a.e[i]=a.e[i]+b.e[i];}
__device__ __constant__ int NS,NT,NR,VOL; __device__ __constant__ float BETA[64]; __device__ __constant__ int NB;
struct Rng{unsigned long long s; __device__ float u(){s+=0x9E3779B97F4A7C15ULL;unsigned long long z=s;z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;z^=z>>31;return ((unsigned)(z>>40)+0.5f)*(1.f/16777216.f);}};
__device__ inline Rng seed(unsigned long long base,unsigned sweep,unsigned site){unsigned long long z=base^((unsigned long long)sweep<<32|site);z=(z^(z>>33))*0xff51afd7ed558ccdULL;z=(z^(z>>33))*0xc4ceb9fe1a85ec53ULL;return Rng{z^(z>>33)};}
// Lage: Index = rep + NR*(mu + 4*(site)), Felder SoA je Matrixelement
__device__ inline M ld(const C*U,int rep,int s,int mu){M m;size_t o=(size_t)rep+(size_t)NR*(mu+4*s),st=(size_t)NR*4*VOL;for(int i=0;i<6;i++)m.e[i]=U[o+st*i];
 // dritte Zeile = konj(kreuz)
 m.e[6]=cj(m.e[1]*m.e[5]-m.e[2]*m.e[4]);m.e[7]=cj(m.e[2]*m.e[3]-m.e[0]*m.e[5]);m.e[8]=cj(m.e[0]*m.e[4]-m.e[1]*m.e[3]);return m;}
__device__ inline void st(C*U,int rep,int s,int mu,M&m){ // Normieren
 float n=1.f/sqrtf(m.e[0].x*m.e[0].x+m.e[0].y*m.e[0].y+m.e[1].x*m.e[1].x+m.e[1].y*m.e[1].y+m.e[2].x*m.e[2].x+m.e[2].y*m.e[2].y);for(int i=0;i<3;i++)m.e[i]=n*m.e[i];
 C p=cj(m.e[0])*m.e[3]+cj(m.e[1])*m.e[4]+cj(m.e[2])*m.e[5];for(int i=0;i<3;i++)m.e[3+i]=m.e[3+i]-p*m.e[i];
 n=1.f/sqrtf(m.e[3].x*m.e[3].x+m.e[3].y*m.e[3].y+m.e[4].x*m.e[4].x+m.e[4].y*m.e[4].y+m.e[5].x*m.e[5].x+m.e[5].y*m.e[5].y);for(int i=3;i<6;i++)m.e[i]=n*m.e[i];
 size_t o=(size_t)rep+(size_t)NR*(mu+4*s),t=(size_t)NR*4*VOL;for(int i=0;i<6;i++)U[o+t*i]=m.e[i];}
__device__ inline int nb(int s,int mu,int d){int c[4]={s%NS,(s/NS)%NS,(s/(NS*NS))%NS,s/(NS*NS*NS)};int L=mu==3?NT:NS;c[mu]=(c[mu]+d+L)%L;return c[0]+NS*(c[1]+NS*(c[2]+NS*c[3]));}
__device__ inline M staple(const C*U,int r,int s,int mu){M S;for(int i=0;i<9;i++)S.e[i]={0,0};int sm=nb(s,mu,1);
 for(int nu=0;nu<4;nu++)if(nu!=mu){int sn=nb(s,nu,1),sd=nb(s,nu,-1),smd=nb(sm,nu,-1);
  // U_nu(s+mu) U_mu^+(s+nu) U_nu^+(s)
  add(S,muld(muld(ld(U,r,sm,nu),ld(U,r,sn,mu)),ld(U,r,s,nu)));
  // U_nu^+(s+mu-nu) U_mu^+(s-nu) U_nu(s-nu)
  M a=ld(U,r,smd,nu),b=ld(U,r,sd,mu),c=ld(U,r,sd,nu); add(S,dmul(mul(b,a),c));}
 return S;}
__device__ inline void sub(M&U,M&W,int p,int q,float beta,Rng&g,int over){ // W=U*S ; linke SU(2)-Drehung in (p,q)
 C a=W.e[3*p+p],b=W.e[3*p+q],c=W.e[3*q+p],d=W.e[3*q+q];
 float k0=.5f*(a.x+d.x),k3=.5f*(a.y-d.y),k1=.5f*(b.y+c.y),k2=.5f*(b.x-c.x); float k=sqrtf(k0*k0+k1*k1+k2*k2+k3*k3); if(k<1e-10f)return; float ik=1.f/k;
 float v0=k0*ik,v1=k1*ik,v2=k2*ik,v3=k3*ik; // W2=k*V
 float h0,h1,h2,h3;
 if(over){h0=2*v0*v0-1; h1=-2*v0*v1;h2=-2*v0*v2;h3=-2*v0*v3;} // V^+ V^+
 else{ float al=2.f*beta/3.f*k; float x0; // Dichte sqrt(1-x0^2) exp(al x0), Kennedy-Pendleton
  int it=0; do{float r1=-logf(g.u())/al,r2=-logf(g.u())/al,cs=cosf(6.28318530718f*g.u());cs*=cs;float dl=r2*cs+r1;x0=1.f-dl;float r3=g.u();if(dl<2.f&&r3*r3<=1.f-.5f*dl)break;}while(++it<400);
  float rr=sqrtf(fmaxf(0.f,1.f-x0*x0)),ct=2.f*g.u()-1.f,ph=6.28318530718f*g.u(),sn=sqrtf(fmaxf(0.f,1.f-ct*ct)); float x1=rr*sn*cosf(ph),x2=rr*sn*sinf(ph),x3=rr*ct;
  // h = X V^+
  h0=x0*v0+x1*v1+x2*v2+x3*v3; h1=-x0*v1+x1*v0+x2*v3-x3*v2; h2=-x0*v2+x2*v0+x3*v1-x1*v3; h3=-x0*v3+x3*v0+x1*v2-x2*v1; }
 C A={h0,h3},B={h2,h1},Cc={-h2,h1},D={h0,-h3};
 for(int j=0;j<3;j++){C u=U.e[3*p+j],w=U.e[3*q+j];U.e[3*p+j]=A*u+B*w;U.e[3*q+j]=Cc*u+D*w;u=W.e[3*p+j];w=W.e[3*q+j];W.e[3*p+j]=A*u+B*w;W.e[3*q+j]=Cc*u+D*w;}
}
// Faerbung: gerade/ungerade geht nur bei geraden Seiten; sonst 3 Farben je ungerader Richtung -> allgemeine Farbe
__device__ __constant__ int NCOL;
__global__ void upd(C*U,const int*list,int n,int mu,unsigned long long base,unsigned sw,int over){
 size_t id=(size_t)blockIdx.x*blockDim.x+threadIdx.x; if(id>=(size_t)n*NR)return; int rep=id%NR,s=list[id/NR]; float be=BETA[rep%NB];
 M S=staple(U,rep,s,mu),V=ld(U,rep,s,mu),W=mul(V,S); Rng g=seed(base,sw*4+mu,(unsigned)(rep+(size_t)NR*s));
 sub(V,W,0,1,be,g,over);sub(V,W,0,2,be,g,over);sub(V,W,1,2,be,g,over); st(U,rep,s,mu,V);}
__global__ void meas(const C*U,double*P){ int rep=blockIdx.x*blockDim.x+threadIdx.x; if(rep>=NR)return; double a=0,b=0;
 for(int s=0;s<VOL;s++)for(int mu=0;mu<4;mu++){int sm=nb(s,mu,1);for(int nu=mu+1;nu<4;nu++){int sn=nb(s,nu,1);M A=mul(ld(U,rep,s,mu),ld(U,rep,sm,nu)),B=mul(ld(U,rep,s,nu),ld(U,rep,sn,mu));float t=0;for(int i=0;i<9;i++)t+=A.e[i].x*B.e[i].x+A.e[i].y*B.e[i].y;(nu==3?b:a)+=t/3.;}}
 P[rep]+=a;P[rep+NR]+=b; P[rep+2*NR]+=(a+b)*(a+b);}
__global__ void init(C*U,int hot,unsigned long long base){size_t id=(size_t)blockIdx.x*blockDim.x+threadIdx.x;if(id>=(size_t)NR*VOL)return;int rep=id%NR,s=id/NR;Rng g=seed(base,4000000000u,(unsigned)id);
 for(int mu=0;mu<4;mu++){M m;for(int i=0;i<9;i++)m.e[i]={hot?g.u()-.5f:0.f,hot?g.u()-.5f:0.f};if(!hot){m.e[0].x=1;m.e[4].x=1;}st(U,rep,s,mu,m);}}
int main(int c,char**v){int Ns=atoi(v[1]),Nt=atoi(v[2]),nr=atoi(v[3]),nth=atoi(v[4]),nm=atoi(v[5]),nor_=atoi(v[6]);unsigned long long sd=atoll(v[7])*0x9E3779B97F4A7C15ULL;int nb_=c-8;float be[64];for(int i=0;i<nb_;i++)be[i]=atof(v[8+i]);
 nr=nr/nb_*nb_; int vol=Ns*Ns*Ns*Nt; cudaMemcpyToSymbol(NS,&Ns,4);cudaMemcpyToSymbol(NT,&Nt,4);cudaMemcpyToSymbol(NR,&nr,4);cudaMemcpyToSymbol(VOL,&vol,4);cudaMemcpyToSymbol(BETA,be,sizeof be);cudaMemcpyToSymbol(NB,&nb_,4);
 C*U;double*P;if(cudaMalloc(&U,(size_t)nr*4*vol*6*sizeof(C))||cudaMalloc(&P,3*nr*8)){puts("Speicher");return 1;}cudaMemset(P,0,3*nr*8);
 // Farben: gierig, so dass kein Nachbar (und kein Diagonalnachbar der Staple) dieselbe Farbe hat -> fuer Verbindung mu genuegt: Plaetze ohne gemeinsame Plakette mit derselben Richtung = keine Nachbarn senkrecht zu mu; Paritaet genuegt bei geraden Seiten
 std::vector<std::vector<int>> F; {auto col=[&](int s){int x[4]={s%Ns,(s/Ns)%Ns,(s/(Ns*Ns))%Ns,s/(Ns*Ns*Ns)};if(Ns%2==0&&Nt%2==0)return (x[0]+x[1]+x[2]+x[3])&1; /* Nt ungerade */ int t=x[3];int k=(t==Nt-1)?2:(t&1);return ((x[0]+x[1]+x[2])&1)*1+2*k;};
  int nc=(Ns%2==0&&Nt%2==0)?2:6;F.resize(nc);for(int s=0;s<vol;s++)F[col(s)].push_back(s);}
 std::vector<int*> L;for(auto&f:F){int*d;cudaMalloc(&d,f.size()*4);cudaMemcpy(d,f.data(),f.size()*4,cudaMemcpyHostToDevice);L.push_back(d);}
 int B=256;init<<<((size_t)nr*vol+B-1)/B,B>>>(U,1,sd);unsigned sw=0;
 auto sweep=[&](int over){for(int mu=0;mu<4;mu++)for(size_t k=0;k<F.size();k++)upd<<<(F[k].size()*(size_t)nr+B-1)/B,B>>>(U,L[k],F[k].size(),mu,sd,sw*8+k,over);sw++;};
 for(int i=0;i<nth;i++){sweep(0);for(int o=0;o<nor_;o++)sweep(1);} for(int i=0;i<nm;i++){sweep(0);for(int o=0;o<nor_;o++)sweep(1);meas<<<(nr+B-1)/B,B>>>(U,P);if(i%50==0)cudaDeviceSynchronize();}
 std::vector<double>h(3*nr);cudaMemcpy(h.data(),P,3*nr*8,cudaMemcpyDeviceToHost); double nps=3.*vol,npt=3.*vol;
 for(int b=0;b<nb_;b++){double m=0,q=0,ms=0,mt=0,vv=0;int n=nr/nb_;for(int i=b;i<nr;i+=nb_){double s=h[i]/nm,t=h[i+nr]/nm;m+=s+t;q+=(s+t)*(s+t);ms+=s;mt+=t;vv+=h[i+2*nr]/nm;}m/=n;q/=n;ms/=n;mt/=n;vv/=n;double er=sqrt((q-m*m)/(n-1));
  printf("%d %d %.4f S %.6f err %.6f  P %.7f err %.7f  Ps %.7f Pt %.7f  var %.3f tau %.2f\n",Ns,Nt,be[b],m,er,m/(nps+npt),er/(nps+npt),ms/nps,mt/npt,vv-m*m,er*er*n*nm/(vv-m*m));}
 }
