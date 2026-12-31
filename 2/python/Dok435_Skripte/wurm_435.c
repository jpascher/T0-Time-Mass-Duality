/* U(3) bei unendlich starker Kopplung ohne Quarkmasse: an jedem Punkt Summe der Dimere = 3, Gewicht je Kante (3-k)!/(3! k!).
   Wurmverfahren: Kopf und Schwanz sind Quellen M. Ausgabe je Block: ts(Zeitrichtung), chi/V, Kanaele P(t) (Pion), R(t) (rho). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2]; static inline uint64_t rn(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double u(){return (rn()>>11)*(1./9007199254740992.);}
int main(int c,char**v){int L=atoi(v[1]),T=atoi(v[2]);double nb_=atof(v[3]);s[0]=atol(v[4])*7919+1;s[1]=88172645463325252ULL;for(int i=0;i<50;i++)rn();
 int V=L*L*L*T;int(*nb)[8]=malloc(sizeof(int)*8*V);signed char*k=calloc(4*V,1);int D[4]={L,L,L,T},st[4]={1,L,L*L,L*L*L};int(*X)[4]=malloc(16*V);
 for(int i=0;i<V;i++){int r=i;for(int d=0;d<4;d++){X[i][d]=r%D[d];r/=D[d];}int*x=X[i];for(int d=0;d<4;d++){nb[i][d]=i+(x[d]==D[d]-1?-(D[d]-1):1)*st[d];nb[i][d+4]=i-(x[d]==0?-(D[d]-1):1)*st[d];}
  for(int d=0;d<3;d++)if(!(x[d]&1))k[4*i+d]=1;}
 double w[4]={1,1./3,1./12,1./36};
#define LK(x,d) ((d)<4?&k[4*(x)+(d)]:&k[4*nb[x][d]+(d)-4])
 int nbin=24;
 for(int b=-3;b<nbin;b++){double tz=0,tg=0,W[4]={0},*P=calloc(T,8),*R=calloc(T,8);int h=-1,t=-1;long NN=nb_*V;long nz=0;double nw=0;
  /* Block beginnt und endet geschlossen */
  for(long q=0;q<NN||h>=0;q++){
   if(h<0){tz++; if((nz++%(V/2+1))==0&&b>=0){double S[4]={0};for(int i=0;i<V;i++){int g=1-2*((X[i][0]+X[i][1]+X[i][2]+X[i][3])&1);for(int d=0;d<4;d++)S[d]+=g*k[4*i+d];}for(int d=0;d<4;d++)W[d]+=S[d]*S[d]/V;nw++;}
    int x=rn()%V,d=rn()&7;signed char*l=LK(x,d);if(*l>0){double r=w[*l-1]/w[*l];if(r>=1||u()<r){--*l;t=x;h=nb[x][d];}}}
   else{tg++;if(b>=0){int*a=X[h],*g=X[t];int e=0,dd[4];for(int f=0;f<4;f++){dd[f]=(a[f]-g[f]+D[f])%D[f];e+=dd[f];}int sg=1-2*(e&1);P[dd[3]]+=sg;R[dd[3]]+=sg*(3-2*((dd[0]&1)+(dd[1]&1)+(dd[2]&1)))/3.;}
    int d=rn()&7,z=nb[h][d];signed char*l=LK(h,d);
    if((rn()&1)){if(z==t&&*l<3){double r=w[*l+1]/w[*l];if(r>=1||u()<r){++*l;h=t=-1;}}}
    else{int e=rn()&7;signed char*o=LK(z,e);if(z!=t||1)if(l!=o&&*l<3&&*o>0){double r=w[*l+1]/w[*l]*w[*o-1]/w[*o];if(r>=1||u()<r){++*l;--*o;h=nb[z][e];}}}}
  }
  /* Oeffnen wird immer versucht, Schliessen nur mit 1/2: G-Gewicht 2/V statt 1/V */
  if(b>=0){printf("%.8g %.8g %.8g",(W[0]+W[1]+W[2])/3/nw,W[3]/nw,tg/tz/2/V);for(int i=0;i<T;i++)printf(" %.8g",P[i]/tz/2);for(int i=0;i<T;i++)printf(" %.8g",R[i]/tz/2);printf("\n");fflush(stdout);}
  free(P);free(R);}
}
