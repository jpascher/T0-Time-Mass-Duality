// Dok. 428, Anhang A, Schritt 9 (Satz 2): die Zellrechnung noch einmal, jede Zahl als Intervall, jede Rundung nach aussen.
// Aufruf durch pruef_428_ein_zehntel.py:  zelle 3 .22 .11 -.04 1.15 .04 .02 .11 1.15 .14 .57 .02 1.25 bew .1484 0 .26 .002 0 0
// Klassen k=0..3 (Zahl der ungeraden Impulszahlen), Klassengewichte a_k, Vielfachheit mindestens N_k = 1,6,12,8.
// V = sum_j c_j [ln(1+r_j) - 1/2 ln(1+H)], r_j = sum_k chi_j(k) a_k, 0 <= H <= sum a_k^2/N_k
// G = sum_j c_j(3-j) ln(1+r_j) - sum_k a_k ln(N_k/a_k) (g_k - 4 C a_k/N_k), g_k = sum_j c_j (j+1) chi_j(k)/(1+r_j)
// obere Schranke: ln durch Tangente in der Mitte, Rest je Klasse konvex in a_k -> Maximum an einem Ende.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct {double lo,hi;} I;
#define EPS 2.3e-16
#define TINY 1e-300
static inline double dn(double x){return x-fabs(x)*EPS-TINY;}
static inline double up(double x){return x+fabs(x)*EPS+TINY;}
static inline I mk(double x){return (I){x,x};}
static inline I add(I a,I b){return (I){dn(a.lo+b.lo),up(a.hi+b.hi)};}
static inline I sub(I a,I b){return (I){dn(a.lo-b.hi),up(a.hi-b.lo)};}
static inline I mul(I a,I b){double p=a.lo*b.lo,q=a.lo*b.hi,r=a.hi*b.lo,s=a.hi*b.hi;double l=fmin(fmin(p,q),fmin(r,s)),h=fmax(fmax(p,q),fmax(r,s));return (I){dn(l),up(h)};}
static inline I dvd(I a,I b){ if(b.lo<=0&&b.hi>=0){fprintf(stderr,"div0\n");exit(1);} I c={dn(1/b.hi),up(1/b.lo)}; return mul(a,c);}
static inline I Lg(I a){ return (I){dn(dn(log(a.lo))),up(up(log(a.hi)))}; }          // glibc: Fehler < 1 ulp
static I CHI[4][4]; static const double Nk[4]={1,6,12,8};
static int NA; static double c[8][4]; static double b[8]; static double C[8]; // c,b sind die exakten double-Werte (die Saetze benutzen genau diese)
static I CI[8];
typedef struct {double L[4],U[4];} Z;
static void VG(const Z*z,int a,I*V,double*Ghi,double*glo){
  I r[4]; for(int j=0;j<4;j++){ r[j]=mk(0); for(int k=0;k<4;k++) r[j]=add(r[j],mul(CHI[j][k],(I){z->L[k],z->U[k]})); }
  I H=mk(0); for(int k=0;k<4;k++){ I u=mk(z->U[k]); H=add(H,dvd(mul(u,u),mk(Nk[k]))); } H.lo=0;
  I v=mk(0); for(int j=0;j<4;j++){ I o=add(mk(1),r[j]); if(o.lo<=1e-3){o.lo=1e-3; if(o.hi<=1e-3)o.hi=1e-3;} v=add(v,mul(mk(c[a][j]),Lg(o))); }
  v=sub(v,mul(mul(mk(.5),CI[a]),Lg(add(mk(1),H)))); *V=v;
  // G
  I kon=mk(0),e[4]; for(int k=0;k<4;k++)e[k]=mk(0);
  double m[4]; for(int k=0;k<4;k++)m[k]=.5*(z->L[k]+z->U[k]);
  for(int j=0;j<3;j++){ I rm=mk(0); for(int k=0;k<4;k++)rm=add(rm,mul(CHI[j][k],mk(m[k]))); I o=add(mk(1),rm); I f=mk(c[a][j]*(3-j)); f=mul(mk(c[a][j]),mk(3-j)); // c_j>=0 fuer j<3 noetig
    if(c[a][j]<0){fprintf(stderr,"c<0\n");exit(1);} kon=add(kon,mul(f,sub(Lg(o),dvd(rm,o)))); for(int k=0;k<4;k++)e[k]=add(e[k],dvd(mul(f,CHI[j][k]),o)); }
  double G=kon.hi; *glo=1e9;
  for(int k=0;k<4;k++){
    I g=mk(0); for(int j=0;j<4;j++){ I o=add(mk(1),r[j]); if(o.lo<=1e-3){*Ghi=1e9;return;} g=add(g,dvd(mul(mul(mk(c[a][j]),mk(j+1)),CHI[j][k]),o)); }
    double gl=g.lo; if(gl<*glo)*glo=gl; if(gl<=0){*Ghi=1e9;return;}
    if(z->U[k]<=0) continue;
    // Bedingungen: w<=1/e ; Konvexitaet: gl/a >= 4C(3-2 ln(N/a))/N  fuer a in [L,U] (schlimmster Fall a=U)
    double wU=z->U[k]/Nk[k]; if(wU>.367){*Ghi=1e9;return;}
    double li=-log(wU); if(gl/z->U[k] < 4*C[a]*1.000001*(3-2*li)/Nk[k]){*Ghi=1e9;return;}
    // ln(1/w)(g-4Cw) fallend in w: g - 4C w >= 0
    if(gl < 4.000001*C[a]*wU){*Ghi=1e9;return;}
    double best=-1e300;
    for(int s=0;s<2;s++){ double a_=s?z->U[k]:z->L[k]; double val; if(a_<=0) val=0; else { I A=mk(a_), w=dvd(A,mk(Nk[k])); I l=Lg(dvd(mk(1),w)); I t=sub(mul(e[k],A),mul(mul(A,l),sub((I){gl,gl},mul(mul(mk(4),CI[a]),w)))); val=t.hi; } if(val>best)best=val; }
    G=up(G+best);
  }
  *Ghi=G;
}
static Z *st; static long top,cap;
static void push(Z z){ if(top==cap){cap=cap?2*cap:1<<16; st=realloc(st,cap*sizeof(Z));} st[top++]=z; }
static void teile(Z z){ static const double gew[4]={1.6,1,.8,.8}; int d=0;double m=-1; for(int k=0;k<4;k++){double q=(z.U[k]-z.L[k])*gew[k]; if(q>m){m=q;d=k;}} double mi=.5*(z.L[d]+z.U[d]); Z y=z; y.U[d]=mi; z.L[d]=mi; push(y);push(z); }
static void anfang(double rm,int n){ top=0; for(int i=0;i<n*n*n*n;i++){ int q=i; Z z; for(int k=0;k<4;k++){int s=q%n;q/=n; z.L[k]=rm*s/n; z.U[k]=rm*(s+1)/n;} push(z);} }
static inline double sumlo(const double*x){double s=0;for(int k=0;k<4;k++)s=dn(s+x[k]);return s;}
static inline double sumhi(const double*x){double s=0;for(int k=0;k<4;k++)s=up(s+x[k]);return s;}
// sup W auf {x<=xs}: Schranke von oben
static double supW(double xs,double tol,double*xarg){
  double best=0; anfang(.25,8); double ob=0; long n=0;
  while(top){ Z z=st[--top]; n++;
    I rr={sumlo(z.L),sumhi(z.U)}; I H=mk(0); for(int k=0;k<4;k++){I u=mk(z.U[k]);H=add(H,dvd(mul(u,u),mk(Nk[k])));}
    double xlo=dn(2*Lg((I){1+rr.lo,1+rr.lo}).lo - Lg((I){1,1+H.hi}).hi); if(xlo>xs) continue;
    double hi=-1e9; for(int a=0;a<NA;a++){I V;double G,g; // obere Schranke mit H>=0, aber Nebenbedingung x<=xs: H >= (1+r)^2/e^xs - 1
      VG(&z,a,&V,&G,&g); double v=V.hi; double hmin=(1+rr.lo)*(1+rr.lo)*exp(-xs)*(1-1e-12)-1; if(hmin>0) v=up(v-.5*C[a]*log1p(hmin)*(1-1e-12)); v/=b[a]; if(v>hi)hi=v;}
    // Probepunkt Mitte
    Z m; for(int k=0;k<4;k++)m.L[k]=m.U[k]=.5*(z.L[k]+z.U[k]); double r=0,h=0; for(int k=0;k<4;k++){r+=m.L[k];h+=m.L[k]*m.L[k]/Nk[k];} double hm=(1+r)*(1+r)*exp(-xs)-1; if(hm<=h){ double hh=hm>0?hm:0; for(int a=0;a<NA;a++){double v=0;for(int j=0;j<4;j++){double q=0;for(int k=0;k<4;k++)q+=.5*(CHI[j][k].lo+CHI[j][k].hi)*m.L[k]; v+=c[a][j]*log1p(q);} v-=.5*C[a]*log1p(hh); v/=b[a]; if(v>best){best=v; if(xarg)for(int k=0;k<4;k++)xarg[k]=m.L[k];}} }
    if(hi<=best+tol){ if(hi>ob)ob=hi; continue; }
    teile(z);
  }
  if(best>ob)ob=best; fprintf(stderr,"supW: %ld Zellen, bester Punkt %.6f\n",n,best); return ob+1e-12; }
// Beweis: in {W<=W0, kl<=r<=rm} gilt G_a/b_a <= -mu fuer jedes a mit V_a/b_a >= W-m0
static int beweis(double W0,double Wlow,double rm,double kl,double mu,double m0,long maxz,long*nz,double*xm){
  anfang(rm,8); long n=0; double tief=1;
  while(top){ Z z=st[--top]; n++; if(n>maxz){*nz=n;return 0;}
    double sl=sumlo(z.L),sh=sumhi(z.U); if(sl>rm) continue; if(sh<kl) continue;
    I V[8];double G[8],g; double wl=-1e9,wh=-1e9; for(int a=0;a<NA;a++){ VG(&z,a,&V[a],&G[a],&g); double q=dn(V[a].lo/b[a]); if(V[a].lo<0)q=dn(V[a].lo/b[a]); if(q>wl)wl=q; q=up(V[a].hi/b[a]); if(q>wh)wh=q; }
    if(wl>W0) continue; if(wh<Wlow) continue;
    int gut=1; if(sh>=rm) gut=0;
    for(int a=0;a<NA&&gut;a++){ double vh=up(V[a].hi/b[a]); if(vh<wl-m0) continue; if(!(G[a]<=-mu*b[a])) gut=0; }
    if(gut){ if(xm){ // groesstes x in der Zelle
        double x=2*log1p(sh); if(x>*xm)*xm=x; } continue; }
    double br=0; for(int k=0;k<4;k++) if(z.U[k]-z.L[k]>br)br=z.U[k]-z.L[k]; if(br<1e-7){ fprintf(stderr,"Zelle zu klein bei a=(%.6f %.6f %.6f %.6f) W=[%.6f,%.6f] G/b=",z.L[0],z.L[1],z.L[2],z.L[3],wl,wh); for(int a=0;a<NA;a++)fprintf(stderr," %.3e",G[a]/b[a]); fprintf(stderr,"\n"); *nz=n; return 0; }
    teile(z);
  }
  *nz=n; return 1; }
static void init(void){ for(int j=0;j<4;j++)for(int k=0;k<4;k++){ static const int z3[4][4]={{3,3,3,3},{3,1,-1,-3},{3,-1,-1,3},{3,-3,3,-3}}; CHI[j][k]=dvd(mk(z3[j][k]),mk(3)); if(z3[j][k]%3==0)CHI[j][k]=mk(z3[j][k]/3); } for(int a=0;a<NA;a++){ CI[a]=mk(0); for(int j=0;j<4;j++)CI[a]=add(CI[a],mk(c[a][j])); C[a]=CI[a].hi; } }
int main(int n,char**v){ // Aufruf: zell NA (c1 c2 c3 b)*NA  Befehl ...
  NA=atoi(v[1]); int p=2; for(int a=0;a<NA;a++){ c[a][0]=1; for(int j=1;j<4;j++)c[a][j]=atof(v[p++]); b[a]=atof(v[p++]); } init();
  while(p<n){ if(!strcmp(v[p],"sup")){ double xs=atof(v[p+1]),tol=atof(v[p+2]); double xa[4]; double w=supW(xs,tol,xa); printf("sup W auf {x<=%.4f} <= %.6f   (bei a = %.5f %.5f %.5f %.5f)\n",xs,w,xa[0],xa[1],xa[2],xa[3]); p+=3; }
    else if(!strcmp(v[p],"bew")){ double W0=atof(v[p+1]),Wl=atof(v[p+2]),rm=atof(v[p+3]),kl=atof(v[p+4]),mu=atof(v[p+5]),m0=atof(v[p+6]); long nz; double xm=0; int g=beweis(W0,Wl,rm,kl,mu,m0,200000000L,&nz,&xm); printf("Beweis W0=%.6f Wlow=%.4f rm=%.3f kl=%.4f mu=%.4g m0=%.1e: %s, %ld Zellen, 2ln(1+r)<=%.4f\n",W0,Wl,rm,kl,mu,m0,g?"JA":"NEIN",nz,xm); p+=7; } else {fprintf(stderr,"?%s\n",v[p]);return 1;} fflush(stdout); }
}
