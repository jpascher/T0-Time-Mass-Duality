/* Dok. 416, Teil 6 des Pruefskripts: eine Menge um eine Galaxie, kugelsymmetrisch, stossfreie Teilchen mit eigener Schwerkraft.
   Einheiten G = M = a0 = 1: Laenge r_M = sqrt(GM/a0), Geschwindigkeit (GMa0)^(1/4), Zeit t0 = (GM/a0^3)^(1/4).
   Aufruf durch pruef_416_gleichgewicht.py --gross; einzeln:
     gcc -O3 -march=native -ffast-math sim_416.c -o sim_416 -lm
     ./sim_416 tab.txt N t_ende dt Menge Waerme Austausch tau gleichmaessig Zufall M_anfang t_wachstum Ausgaben
   Austausch: 0 keiner; 1 Menge, dm/dt = -(m/tau) sinh(ln p/p_soll); 2 nur Waerme mit demselben Vorzeichen;
   3 nur Waerme, umgekehrt. p_soll kommt allein von der sichtbaren Masse (Tabelle). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define NT 1600
#define NB 240
#define NQ 36
static double rt[NT],mb[NT],pt[NT],rh[NT],s2[NT],mm[NT],lr0,dlr;
static unsigned long long sd=88172645463325252ULL;
static double U(void){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)*(1.0/9007199254740992.0);}
static double Ga(void){return sqrt(-2*log(U()+1e-300))*cos(6.283185307179586*U());}
static double T(const double*t,double r){double x=(log(r)-lr0)/dlr;if(x<0)return t[0];int i=(int)x;if(i>=NT-1)return t[NT-1];double f=x-i;return t[i]*(1-f)+t[i+1]*f;}
static int N;static double *r,*vr,*vt,*m,*a,H[NB+2],C[NB+2],l0,dl,rmin=0.02,fb;
static void kraft(void){                       /* Masse innerhalb r: Teilchen gezaehlt, sichtbare Masse aus der Tabelle */
  for(int k=0;k<=NB;k++)H[k]=0;
  for(int i=0;i<N;i++){int k=r[i]<=rmin?-1:(int)((log(r[i])-l0)/dl);if(k>=NB)k=NB-1;H[k+1]+=m[i];}
  C[0]=0;for(int k=0;k<=NB;k++)C[k+1]=C[k]+H[k];
  for(int i=0;i<N;i++){double x=(log(r[i])-l0)/dl,M;if(x<=0)M=C[1]*pow(r[i]/rmin,3);else{int k=(int)x;if(k>=NB)k=NB-1;double u=x-k;M=C[k+1]+u*H[k+1];}a[i]=-(M+fb*T(mb,r[i]))/(r[i]*r[i]);}
}
int main(int c,char**v){
  if(c<14)return 2;
  FILE*f=fopen(v[1],"r");if(!f)return 1;
  for(int i=0;i<NT;i++)if(fscanf(f,"%lf %lf %lf %lf %lf %lf",rt+i,mb+i,pt+i,rh+i,s2+i,mm+i)!=6)return 1;
  fclose(f);
  N=atoi(v[2]);double te=atof(v[3]),dt=atof(v[4]),fM=atof(v[5]),fS=atof(v[6]);int mode=atoi(v[7]);double tau=atof(v[8]);int uni=atoi(v[9]);
  sd^=(unsigned long long)atoi(v[10])*2654435761ULL;for(int i=0;i<50;i++)U();
  double mb0=atof(v[11]),tw=atof(v[12]);int na=atoi(v[13]);fb=mb0;
  lr0=log(rt[0]);dlr=(log(rt[NT-1])-lr0)/(NT-1);double R=rt[NT-1];l0=log(rmin);dl=(log(R)-l0)/NB;double lq=log(0.1),ql=(log(R)-lq)/NQ;
  r=malloc(8*N);vr=malloc(8*N);vt=malloc(8*N);m=malloc(8*N);a=malloc(8*N);
  for(int i=0;i<N;i++){double rr=r[i]=rmin*exp(U()*log(R/rmin)),de,sg;
    if(uni){de=mm[NT-1]/(4*M_PI/3*R*R*R);sg=0.5;}else{de=T(rh,rr);sg=T(s2,rr);}
    m[i]=fM*4*M_PI*rr*rr*rr*de*log(R/rmin)/N;double s=sqrt(sg*fS),x=s*Ga(),y=s*Ga();vr[i]=s*Ga();vt[i]=sqrt(x*x+y*y);}
  double P[NQ],Q[NQ],t=0,next=0;int st=0;kraft();
  while(1){
    if(t>=next-1e-9){printf("%.2f",t);double rs[8]={0.3,0.5,1,2,4,10,20,35};
      for(int j=0;j<8;j++){double x=(log(rs[j])-l0)/dl;int k=(int)x;printf(" %.4f",sqrt((C[k+1]+(x-k)*H[k+1]+fb*T(mb,rs[j]))/rs[j]));}
      printf("\n");fflush(stdout);next+=te/na;}
    if(t>=te)break;
    for(int h=0;h<2;h++){double d=dt/2;            /* halber Weg, Stoss, halber Weg; Drehimpuls bleibt erhalten */
      for(int i=0;i<N;i++){double x=r[i]+vr[i]*d,y=vt[i]*d,q=sqrt(x*x+y*y),w=(vr[i]*x+vt[i]*y)/q;vt[i]=fabs(vt[i]*x-vr[i]*y)/q;vr[i]=w;r[i]=q;
        if(r[i]>R){r[i]=2*R-r[i];if(r[i]<rmin)r[i]=R*0.99;vr[i]=-fabs(vr[i]);}}
      if(!h){kraft();for(int i=0;i<N;i++)vr[i]+=a[i]*dt;}}
    if(mode){
      if(st%5==0){for(int k=0;k<NQ;k++)P[k]=0;
        for(int i=0;i<N;i++){if(r[i]<=0.1)continue;int k=(int)((log(r[i])-lq)/ql);if(k>=0&&k<NQ)P[k]+=m[i]*(vr[i]*vr[i]+vt[i]*vt[i])/3;}
        for(int k=0;k<NQ;k++){double r1=0.1*exp(k*ql),r2=0.1*exp((k+1)*ql),V=4*M_PI/3*(r2*r2*r2-r1*r1*r1),pe=fb*T(pt,sqrt(r1*r2)),q=log((P[k]/V+1e-9*pe)/pe);Q[k]=q>2?2:q<-2?-2:q;}}
      for(int i=0;i<N;i++){double x=(log(r[i])-lq)/ql-0.5,q;if(x<=0)q=Q[0];else if(x>=NQ-1)q=Q[NQ-1];else{int k=(int)x;q=Q[k]+(x-k)*(Q[k+1]-Q[k]);}
        double s=sinh(q)*dt/tau;if(mode==1)m[i]*=exp(-s);else{double g=exp(mode==2?-0.5*s:0.5*s);vr[i]*=g;vt[i]*=g;}}}
    t+=dt;st++;fb=t<tw?mb0+(1-mb0)*t/tw:1;}
  return 0;}
