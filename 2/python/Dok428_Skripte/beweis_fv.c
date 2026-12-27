// Dok. 428, Satz 3, Schritt 4.  Schranke fuer F = sup ||E D^8(U)|| und V = sup z(2E)/z(E)^2 beim Gewicht exp(beta/3 Re tr(U E)), E = Summe von 4 Matrizen aus SU(3).
// Weg: E = V diag(t1,t2,w) W * 6/beta, w = t3 e^{i theta} komplex, also VIER reelle Parameter eta=(t1,t2,Re w,Im w), der Exponent ist darin linear.
// Je Kasten: Wert und erste Ableitungen in der Mitte (exakte Reihe), dritte Kumulante als Restschranke:
//   |<g>''| = |E (g-<g>)(X-<X>)^2| <= 2 E X^2 <= 8 (Summe|D_i|)^2,  also Rest <= 4 (h1+h2+sqrt(h3^2+h4^2))^2 ; bei ln V: 8 (...)^2.
// Gebiet: t1>=t2>=|w|, t1<=T, t1+t2+|w| <= 3T cos(theta/3), T=4 beta/6, Im w>=0 (komplexe Konjugation).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex C;
typedef struct {int n,nu[12000],e[12000][3]; double c[12000];} Taf;
static Taf A,B,A2;                                          // Tafeln k26.txt, k36.txt, k44.txt aus beweis_koeff.py im Arbeitsordner
static void lies(const char*f,Taf*t){FILE*g=fopen(f,"r"); if(!g||fscanf(g,"%d",&t->n)!=1)exit(1); for(int i=0;i<t->n;i++) if(fscanf(g,"%d %d %d %d %lf",&t->nu[i],&t->e[i][0],&t->e[i][1],&t->e[i][2],&t->c[i])!=5)exit(1); fclose(g);}
#define NQ 49
// Ordnungen (k,l) der Ableitungen nach (a_i,b_i)
enum {O00,O10,O01,O11,O20,O02,O21,O12,NO};
static const int OK[NO]={0,1,0,1,2,0,2,1},OL[NO]={0,0,1,1,0,2,1,2};
static int plan[NQ][3]; // je Groesse die Ordnung fuer i=0,1,2
static void mkplan(void){ int q=0; int P[3][3]={{0,1,2},{0,2,1},{1,2,0}};
  plan[q][0]=plan[q][1]=plan[q][2]=O00; q++;
  for(int i=0;i<3;i++) for(int s=0;s<2;s++){ for(int k=0;k<3;k++)plan[q][k]=O00; plan[q][i]=s?O01:O10; q++; }       // 1..6: dz/da_i, dz/db_i
  for(int p=0;p<3;p++){ int i=P[p][0],j=P[p][1],k=P[p][2];                                                              // N_ij = E U_ii conj U_jj
    int L[7][3]={{O10,O01,O00},{O20,O01,O00},{O11,O01,O00},{O10,O11,O00},{O10,O02,O00},{O10,O01,O10},{O10,O01,O01}};   // Wert, da_i, db_i, da_j, db_j, da_k, db_k
    for(int m=0;m<7;m++){ plan[q][i]=L[m][0]; plan[q][j]=L[m][1]; plan[q][k]=L[m][2]; q++; } }
  for(int i=0;i<3;i++){ int j=(i+1)%3,k=(i+2)%3; int L[7][3]={{O11,O00,O00},{O21,O00,O00},{O12,O00,O00},{O11,O10,O00},{O11,O01,O00},{O11,O00,O10},{O11,O00,O01}};
    for(int m=0;m<7;m++){ plan[q][i]=L[m][0]; plan[q][j]=L[m][1]; plan[q][k]=L[m][2]; q++; } }
  if(q!=NQ){printf("Plan\n");exit(1);} }
static double ff(int a,int k){ double r=1; for(int i=0;i<k;i++) r*=(a-i); return r; }
static void reihe(const Taf*t,const C*a,const C*b,C*Q,int nq){
  static C pa[3][64],pb[3][64]; for(int i=0;i<3;i++){pa[i][0]=pb[i][0]=1;for(int m=1;m<64;m++){pa[i][m]=pa[i][m-1]*a[i];pb[i][m]=pb[i][m-1]*b[i];}}
  static C w[16][2][3][24][NO]; int NU=0; for(int m=0;m<t->n;m++) if(t->nu[m]>NU)NU=t->nu[m];
  int NM=0; for(int m=0;m<t->n;m++) for(int i=0;i<3;i++) if(t->e[m][i]>NM)NM=t->e[m][i];
  for(int nu=0;nu<=NU;nu++) for(int s=0;s<(nu?2:1);s++) for(int i=0;i<3;i++) for(int n=0;n<=NM;n++){ int al=n+(s?0:nu),be=n+(s?nu:0);
      for(int o=0;o<(nq>7?NO:3);o++){ int k=OK[o],l=OL[o]; w[nu][s][i][n][o]=(al<k||be<l)?0:ff(al,k)*ff(be,l)*pa[i][al-k]*pb[i][be-l]; } }
  for(int q=0;q<nq;q++)Q[q]=0;
  for(int m=0;m<t->n;m++){ int nu=t->nu[m]; for(int s=0;s<(nu?2:1);s++){ C*w0=w[nu][s][0][t->e[m][0]],*w1=w[nu][s][1][t->e[m][1]],*w2=w[nu][s][2][t->e[m][2]]; double c=t->c[m];
      for(int q=0;q<nq;q++) Q[q]+=c*w0[plan[q][0]]*w1[plan[q][1]]*w2[plan[q][2]]; } } }
// Werte und Ableitungen nach eta: z,dz ; N[p],dN ; P[i],dP
typedef struct {double z,dz[4]; C N[3],dN[3][4]; double P[3],dP[3][4];} Werte;
static void rechne(const double*eta,Werte*W){ C w=eta[2]+I*eta[3]; C a[3]={eta[0],eta[1],w},b[3]={eta[0],eta[1],conj(w)},Q[NQ]; reihe(&A,a,b,Q,NQ);
  C z=Q[0]; W->z=creal(z); C da[3],db[3]; for(int i=0;i<3;i++){da[i]=Q[1+2*i];db[i]=Q[2+2*i];}
  C dz[4]={da[0]+db[0],da[1]+db[1],da[2]+db[2],I*(da[2]-db[2])}; for(int k=0;k<4;k++)W->dz[k]=creal(dz[k]);
  int Pp[3][3]={{0,1,2},{0,2,1},{1,2,0}};
  for(int p=0;p<6;p++){ C*q=Q+7+7*p; int id[3]; if(p<3)memcpy(id,Pp[p],sizeof id); else {id[0]=p-3;id[1]=(p-2)%3;id[2]=(p-1)%3;}
    C xa[3],xb[3]; for(int m=0;m<3;m++){xa[id[m]]=q[1+2*m];xb[id[m]]=q[2+2*m];}
    C f=q[0]/z; C d[4]={xa[0]+xb[0],xa[1]+xb[1],xa[2]+xb[2],I*(xa[2]-xb[2])};
    for(int k=0;k<4;k++){ C g=(d[k]-f*dz[k])/z; if(p<3)W->dN[p][k]=g; else W->dP[p-3][k]=creal(g); }
    if(p<3)W->N[p]=f; else W->P[p-3]=creal(f); } }
static double cartan(const double*p){ double a=(1-p[0]-p[1]+p[2])/2,b=(1-p[0]-p[2]+p[1])/2,c=(1-p[1]-p[2]+p[0])/2,s=a+b+c,d=sqrt(fmax(0,a*a+b*b+c*c-a*b-b*c-c*a)); return fmax(fabs(1-s+d),fabs(1-s-d)); }
static double T,Fs,Vs,tolF=2e-6,tolV=2e-6,maxF=0,maxV=0; static long nb=0,nw=0; static double wF[4],wV[4];
static int tief(double*m,double*h,int t){
  double lo[4],hi[4]; for(int k=0;k<4;k++){lo[k]=m[k]-h[k];hi[k]=m[k]+h[k];}
  if(hi[0]<lo[1]) return 1;
  double dx=fmax(0,fmax(lo[2],-hi[2])),dy=fmax(0,lo[3]),rm=sqrt(dx*dx+dy*dy); if(hi[1]<rm) return 1;
  double th=4; for(int i=0;i<2;i++)for(int j=0;j<2;j++){ double x=i?hi[2]:lo[2],y=j?hi[3]:fmax(0,lo[3]); double q=(x==0&&y==0)?0:atan2(y,x); if(q<th)th=q; } if(lo[2]<=0&&hi[2]>=0&&lo[3]<=0)th=0;
  if(lo[0]+lo[1]+rm>3*T*cos(th/3)+1e-12) return 1;
  nb++; double S=h[0]+h[1]+sqrt(h[2]*h[2]+h[3]*h[3]),eF=4*S*S,eV=8*S*S; int ok=1;
  if(eF>Fs||eV>log(Vs)||hypot(m[2],m[3])>1.1*T) ok=0;       // Reihenrest gilt fuer |t_i|<=1,1 T
  if(ok){ nw++; Werte W; rechne(m,&W); if(W.z<=0){printf("z<=0\n");return 0;}
    double f0=0; for(int p=0;p<3;p++)f0=fmax(f0,cabs(W.N[p])); f0=fmax(f0,cartan(W.P)); int drin=(m[0]>=m[1]&&m[1]>=hypot(m[2],m[3])&&m[0]+m[1]+hypot(m[2],m[3])<=3*T*cos(atan2(m[3],m[2])/3)); if(drin&&f0>maxF){maxF=f0;memcpy(wF,m,sizeof wF);}
    for(int c=0;c<16&&ok;c++){ double d[4]; for(int k=0;k<4;k++)d[k]=(c>>k&1)?h[k]:-h[k];
      for(int p=0;p<3;p++){ C x=W.N[p]; for(int k=0;k<4;k++)x+=W.dN[p][k]*d[k]; if(cabs(x)+eF+tolF>Fs)ok=0; }
      double pp[3]; for(int i=0;i<3;i++){pp[i]=W.P[i];for(int k=0;k<4;k++)pp[i]+=W.dP[i][k]*d[k];} if(cartan(pp)+eF+tolF>Fs)ok=0; }
    if(ok){ C w=2*(m[2]+I*m[3]); C a[3]={2*m[0],2*m[1],w},b[3]={2*m[0],2*m[1],conj(w)},Q[7]; reihe(&B,a,b,Q,7); double z2=creal(Q[0]); C g[4]={Q[1]+Q[2],Q[3]+Q[4],Q[5]+Q[6],I*(Q[5]-Q[6])};
      double l=log(z2)-2*log(W.z); if(drin&&exp(l)>maxV){maxV=exp(l);memcpy(wV,m,sizeof wV);} for(int k=0;k<4;k++) l+=h[k]*fabs(2*creal(g[k])/z2-2*W.dz[k]/W.z); if(l+eV+tolV>log(Vs))ok=0; } }
  if(ok) return 1;
  int k=0; for(int i=1;i<4;i++) if(h[i]>h[k])k=i; if(h[k]<1e-5){printf("zu klein bei %.5f %.5f %.5f %.5f\n",m[0],m[1],m[2],m[3]);return 0;}
  double m0=m[k]; h[k]/=2; m[k]=m0-h[k]; int r=tief(m,h,t+1); m[k]=m0+h[k]; if(r) r=tief(m,h,t+1); m[k]=m0; h[k]*=2; return r; }
int main(int c,char**v){ double beta=atof(v[1]); Fs=atof(v[2]); Vs=atof(v[3]); mkplan(); lies("k26.txt",&A); lies("k36.txt",&B); T=4*beta/6;
  if(c>4){ double e[4]; for(int k=0;k<4;k++)e[k]=atof(v[4+k]); Werte W; rechne(e,&W); printf("z=%.12f\n",W.z); for(int p=0;p<3;p++)printf("N%d=%.9f%+.9fi  d:",p,creal(W.N[p]),cimag(W.N[p])),printf(" %.6f%+.6fi %.6f%+.6fi %.6f%+.6fi %.6f%+.6fi\n",creal(W.dN[p][0]),cimag(W.dN[p][0]),creal(W.dN[p][1]),cimag(W.dN[p][1]),creal(W.dN[p][2]),cimag(W.dN[p][2]),creal(W.dN[p][3]),cimag(W.dN[p][3]));
    for(int i=0;i<3;i++)printf("P%d=%.9f d: %.6f %.6f %.6f %.6f\n",i,W.P[i],W.dP[i][0],W.dP[i][1],W.dP[i][2],W.dP[i][3]); printf("dz/z: %.9f %.9f %.9f %.9f cartan %.9f\n",W.dz[0]/W.z,W.dz[1]/W.z,W.dz[2]/W.z,W.dz[3]/W.z,cartan(W.P)); return 0; }
  // Rest der Reihen an der oberen Ecke (alle Koeffizienten positiv): Unterschied der langen und kurzen Tafel bei t=(T,T,T)
  { double T1=1.1*T; C a[3]={T1,T1,T1},Q1[NQ],Q2[NQ],Q3[7],Q4[7]; reihe(&A,a,a,Q1,NQ); reihe(&B,a,a,Q2,NQ); double r=0; for(int q=0;q<NQ;q++)r=fmax(r,creal(Q2[q]-Q1[q])); C b[3]={2*T1,2*T1,2*T1}; lies("k44.txt",&A2); reihe(&B,b,b,Q3,7); reihe(&A2,b,b,Q4,7); double r2=0; for(int q=0;q<7;q++)r2=fmax(r2,creal(Q4[q]-Q3[q])); printf("Reihenrest bei 1,1 T: %.2e (49 Groessen, t), %.2e (7 Groessen, 2t)",r,r2); C c1[3]={T,T,T},c2[3]={2*T,2*T,2*T}; reihe(&A,c1,c1,Q1,1); reihe(&B,c2,c2,Q3,1); printf("; z(4b)=%.12f z(8b)=%.10f\n",creal(Q1[0]),creal(Q3[0])); }
  double m[4]={T/2,T/2,0,T/2},h[4]={T/2,T/2,T,T/2}; int ok=tief(m,h,0);
  printf("%s beta=%g: F<=%g V<=%g; Kaesten %ld, gerechnet %ld; groesste Werte an Kastenmitten im Gebiet F=%.6f bei (%.4f %.4f %.4f %.4f), V=%.6f bei (%.4f %.4f %.4f %.4f), T=%.6f\n",ok?"BEWIESEN":"NICHT BEWIESEN",beta,Fs,Vs,nb,nw,maxF,wF[0],wF[1],wF[2],wF[3],maxV,wV[0],wV[1],wV[2],wV[3],T); return !ok; }
