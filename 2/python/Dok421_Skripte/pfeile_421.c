/* Dok. 421, Abschnitt "Warum die Stufe stehen bleibt": Pfeile auf einem Ring mit L Plaetzen, jeder richtet sich nach seinen Nachbarn.
   N = 2: Drehungen in einer Ebene, sie vertauschen. N = 3: Drehungen im Raum, sie vertauschen nicht. Sonst ist alles gleich.
   Gewicht exp(beta * Summe ueber Nachbarn n.n') auf L x T Plaetzen, Cluster-Verfahren nach Wolff mit verbessertem Schaetzer.
   Uebersetzen: gcc -O3 -o pfeile_421 pfeile_421.c -lm      Aufruf: ./pfeile_421 N beta L T anlauf messungen saat t1 t2
   Ausgabe: N, beta, L, T, Stufe (Energie des ersten Zustands ueber dem Grundzustand, in 1/Platz), Fehler, Stufe mal L.
   Die Werte der Abbildung stehen in pfeile_421.txt. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline double zuf(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return (r>>11)*0x1.0p-53;}
static void saat(uint64_t z){for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t x=z;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;s[i]=x^(x>>31);}}
static void richtung(int N,double*r){ if(N==2){double w=2*M_PI*zuf();r[0]=cos(w);r[1]=sin(w);r[2]=0;}
  else{double z=2*zuf()-1,w=2*M_PI*zuf(),q=sqrt(1-z*z);r[0]=q*cos(w);r[1]=q*sin(w);r[2]=z;}}
int main(int c,char**v){
  int N=atoi(v[1]);double b=atof(v[2]);int L=atoi(v[3]),T=atoi(v[4]);long an=atol(v[5]),me=atol(v[6]);saat(atol(v[7]));
  long V=(long)L*T;double*n=malloc(3*V*sizeof(double));int*st=malloc(V*sizeof(int));char*in=calloc(V,1);
  for(long i=0;i<V;i++)richtung(N,n+3*i);
  int K=T/2+1,B=40;double*C=calloc((size_t)K*B,sizeof(double)),*P=malloc(T*sizeof(double)),*sum=calloc(K,sizeof(double));
  for(long k=0;k<an+me;k++){
    double r[3];richtung(N,r);long x0=(long)(zuf()*V);int sp=0;long g=0;st[sp++]=x0;in[x0]=1;memset(P,0,T*sizeof(double));int*lst=st;(void)lst;
    static int*alle=0;if(!alle)alle=malloc(V*sizeof(int));
    while(sp){long x=st[--sp];alle[g++]=x;double*a=n+3*x;double pa=a[0]*r[0]+a[1]*r[1]+a[2]*r[2];int i=x%L,t=x/L;P[t]+=pa;
      long nb[4]={(i+1)%L+(long)L*t,(i+L-1)%L+(long)L*t,i+(long)L*((t+1)%T),i+(long)L*((t+T-1)%T)};
      for(int j=0;j<4;j++){long y=nb[j];if(in[y])continue;double*d=n+3*y;double pd=d[0]*r[0]+d[1]*r[1]+d[2]*r[2];double w=2*b*pa*pd;if(w>0&&zuf()<1-exp(-w)){in[y]=1;st[sp++]=y;}}}
    for(long q=0;q<g;q++){long x=alle[q];double*a=n+3*x;double p=2*(a[0]*r[0]+a[1]*r[1]+a[2]*r[2]);a[0]-=p*r[0];a[1]-=p*r[1];a[2]-=p*r[2];in[x]=0;}
    if(k>=an){int bl=(int)((k-an)*B/me);
      /* nur belegte Zeiten */
      static int*tt=0;static int nt;if(!tt)tt=malloc(T*sizeof(int));nt=0;for(int t=0;t<T;t++)if(P[t]!=0)tt[nt++]=t;
      double f=(double)N/g;for(int a=0;a<nt;a++)for(int d=0;d<nt;d++){int u=tt[d]-tt[a];if(u<0)u+=T;if(u<K)C[(size_t)bl*K+u]+=f*P[tt[a]]*P[tt[d]];}}
  }
  /* Stufe: cosh-Verhaeltnis zwischen t1 und t2, t1 = L (hoehere Zustaende abgeklungen), Jackknife */
  int t1=atoi(c>8?v[8]:"0"),t2=atoi(c>9?v[9]:"0");if(!t1)t1=L;if(!t2)t2=T/4;if(t2<=t1)t2=t1+1;
  for(int q=0;q<B;q++)for(int t=0;t<K;t++)sum[t]+=C[(size_t)q*K+t];
  double w[41];for(int q=0;q<=B;q++){double c1=sum[t1]-(q<B?C[(size_t)q*K+t1]:0),c2=sum[t2]-(q<B?C[(size_t)q*K+t2]:0),R=c1/c2,lo=1e-7,hi=10;
    for(int i=0;i<200;i++){double m=(lo+hi)/2;double f=exp(m*(t2-t1))*(1+exp(-2*m*(T/2.-t1)))/(1+exp(-2*m*(T/2.-t2)));if(f<R)lo=m;else hi=m;}w[q]=(lo+hi)/2;}
  double er=0;for(int q=0;q<B;q++)er+=(w[q]-w[B])*(w[q]-w[B]);er=sqrt(er*(B-1)/B);
  printf("%d %.4f %d %d %.6f %.6f %.5f\n",N,b,L,T,w[B],er,w[B]*L);
  return 0;}
