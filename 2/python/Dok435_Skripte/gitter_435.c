/* SU(3) mit einem Feld von Gitterquarks (staggered, entspricht vier gleich schweren Sorten), Hybrid-Monte-Carlo.
   S = -(beta/3) Summe Re tr U_P + chi^ (2m + D) chi, D = Summe eta (U chi(x+mu) - U^+ chi(x-mu)), zeitlich antiperiodisch.
   Aufruf: gitter_435 L T beta m Laeufe Verwerfen Schritte Saat. Zeile: Plakette, exp(-dH), Annahme, chi^chi, Pion(t), rho(t) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex C; typedef struct{C a[3][3];}M; typedef struct{C c[3];}W;
#define E(m,k) (((C*)&(m))[k])
static int L,T,V; static int (*up)[4],(*dn)[4],*par,(*X)[4]; static double (*et)[4]; static M (*U)[4]; static double m2;
static double g(){static int h=0;static double s;if(h){h=0;return s;}double a=drand48(),b=drand48();a=sqrt(-2*log(1-a));h=1;s=a*sin(2*M_PI*b);return a*cos(2*M_PI*b);}
static M mm(M a,M b){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.a[i][j]=a.a[i][0]*b.a[0][j]+a.a[i][1]*b.a[1][j]+a.a[i][2]*b.a[2][j];return r;}
static M dg(M a){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.a[i][j]=conj(a.a[j][i]);return r;}
static M ta(M a){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.a[i][j]=.5*(a.a[i][j]-conj(a.a[j][i]));C t=(r.a[0][0]+r.a[1][1]+r.a[2][2])/3;for(int i=0;i<3;i++)r.a[i][i]-=t;return r;}
static void uni(M*u){C*a=u->a[0],*b=u->a[1],*c=u->a[2];double n=0;for(int i=0;i<3;i++)n+=creal(a[i]*conj(a[i]));n=1/sqrt(n);for(int i=0;i<3;i++)a[i]*=n;C s=0;for(int i=0;i<3;i++)s+=conj(a[i])*b[i];for(int i=0;i<3;i++)b[i]-=s*a[i];n=0;for(int i=0;i<3;i++)n+=creal(b[i]*conj(b[i]));n=1/sqrt(n);for(int i=0;i<3;i++)b[i]*=n;
 c[0]=conj(a[1]*b[2]-a[2]*b[1]);c[1]=conj(a[2]*b[0]-a[0]*b[2]);c[2]=conj(a[0]*b[1]-a[1]*b[0]);}
static M ex(M p,double e){M r,q;memset(&r,0,sizeof r);for(int i=0;i<3;i++)r.a[i][i]=1;q=r;for(int n=1;n<14;n++){q=mm(q,p);for(int i=0;i<9;i++){E(q,i)*=e/n;E(r,i)+=E(q,i);}}return r;}
/* r = D v, nur auf Punkten der Paritaet P */
static void D(W*r,W*v,int P){for(int x=0;x<V;x++)if(par[x]==P){C s[3]={0};for(int d=0;d<4;d++){int y=up[x][d],z=dn[x][d];M*u=&U[x][d],*w=&U[z][d];double e=et[x][d],f=et[z][d];
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)s[i]+=e*u->a[i][j]*v[y].c[j]-f*conj(w->a[j][i])*v[z].c[j];}for(int i=0;i<3;i++)r[x].c[i]=s[i];}}
static double nn(W*a,int P){double s=0;for(int x=0;x<V;x++)if(par[x]==P)for(int i=0;i<3;i++)s+=creal(a[x].c[i]*conj(a[x].c[i]));return s;}
static W *t1,*t2,*rr,*pp;
static int cg(W*x,W*b,int P,double tol){double bb=nn(b,P),r0;int k;for(int i=0;i<V;i++)if(par[i]==P){memset(&x[i],0,sizeof(W));rr[i]=pp[i]=b[i];}r0=bb;if(bb==0)return 0;
 for(k=0;k<4000&&r0>tol*tol*bb;k++){D(t1,pp,!P);D(t2,t1,P);double a=0;for(int i=0;i<V;i++)if(par[i]==P)for(int c=0;c<3;c++){t2[i].c[c]=m2*m2*pp[i].c[c]-t2[i].c[c];a+=creal(conj(pp[i].c[c])*t2[i].c[c]);}a=r0/a;double n=0;
  for(int i=0;i<V;i++)if(par[i]==P)for(int c=0;c<3;c++){x[i].c[c]+=a*pp[i].c[c];rr[i].c[c]-=a*t2[i].c[c];n+=creal(rr[i].c[c]*conj(rr[i].c[c]));}double be=n/r0;r0=n;for(int i=0;i<V;i++)if(par[i]==P)for(int c=0;c<3;c++)pp[i].c[c]=rr[i].c[c]+be*pp[i].c[c];}return k;}
static double plak(){double s=0;for(int x=0;x<V;x++)for(int a=0;a<4;a++)for(int b=0;b<a;b++){M q=mm(mm(U[x][a],U[up[x][a]][b]),dg(mm(U[x][b],U[up[x][b]][a])));s+=creal(q.a[0][0]+q.a[1][1]+q.a[2][2]);}return s;}
int main(int ac,char**v){L=atoi(v[1]);T=atoi(v[2]);double beta=atof(v[3]);m2=2*atof(v[4]);int N=atoi(v[5]),TH=atoi(v[6]),S=atoi(v[7]);srand48(atol(v[8]));V=L*L*L*T;
 up=malloc(16*V);dn=malloc(16*V);X=malloc(16*V);par=malloc(4*V);et=malloc(32*V);U=malloc(sizeof(M)*4*V);M(*O)[4]=malloc(sizeof(M)*4*V),(*p)[4]=malloc(sizeof(M)*4*V);
 W*ph=calloc(V,sizeof(W)),*x_=calloc(V,sizeof(W)),*R=calloc(V,sizeof(W)),*tmp=calloc(V,sizeof(W));t1=calloc(V,sizeof(W));t2=calloc(V,sizeof(W));rr=calloc(V,sizeof(W));pp=calloc(V,sizeof(W));
 int DD[4]={L,L,L,T},st[4]={1,L,L*L,L*L*L};
 for(int i=0;i<V;i++){int r=i,s=0;for(int d=0;d<4;d++){X[i][d]=r%DD[d];r/=DD[d];}for(int d=0;d<4;d++){et[i][d]=(s&1)?-1:1;if(d==3&&X[i][3]==T-1)et[i][d]*=-1;s+=X[i][d];up[i][d]=i+(X[i][d]==DD[d]-1?1-DD[d]:1)*st[d];dn[i][d]=i-(X[i][d]==0?1-DD[d]:1)*st[d];}par[i]=s&1;
  for(int d=0;d<4;d++){for(int k=0;k<9;k++)E(U[i][d],k)=g()+I*g();uni(&U[i][d]);}}
 for(int tr=0;tr<N+TH;tr++){
  double H0=0,H1=0;for(int x=0;x<V;x++)for(int d=0;d<4;d++){M q;for(int k=0;k<9;k++)E(q,k)=(g()+I*g())/sqrt(2.);M h=ta(q);p[x][d]=h;for(int k=0;k<9;k++)H0+=creal(E(h,k)*conj(E(h,k)));}
  for(int x=0;x<V;x++)for(int c=0;c<3;c++){R[x].c[c]=(g()+I*g())/sqrt(2.);}H0+=nn(R,0)+nn(R,1)-beta/3*plak();D(tmp,R,0);for(int x=0;x<V;x++)if(!par[x])for(int c=0;c<3;c++)ph[x].c[c]=m2*R[x].c[c]-tmp[x].c[c];
  /* phi^+ A^-1 phi mit A=(M^+M)_ee: phi=(M^+R)_e, Verteilung wie A^(1/2) Gauss */
  cg(x_,ph,0,1e-9);{double s=0;for(int x=0;x<V;x++)if(!par[x])for(int c=0;c<3;c++)s+=creal(conj(ph[x].c[c])*x_[x].c[c]);H0+=s-nn(R,0)-nn(R,1);}
  memcpy(O,U,sizeof(M)*4*V);double e=1./S;
  /* Omelyan: lambda p, 1/2 U, (1-2lambda) p, 1/2 U, lambda p */
  double la=.1931833;
  for(int k=0;k<=2*S;k++){double w=(k==0||k==2*S)?la*e:((k&1)?(1-2*la)*e:2*la*e);
   cg(x_,ph,0,1e-7);D(tmp,x_,1);
   for(int x=0;x<V;x++)for(int d=0;d<4;d++){M F;int y=up[x][d];M q;W*a=par[x]?&tmp[x]:&tmp[y],*b=par[x]?&x_[y]:&x_[x];
     if(par[x]){M z;for(int i=0;i<3;i++)for(int j=0;j<3;j++)z.a[i][j]=a->c[i]*conj(b->c[j]);q=mm(z,dg(U[x][d]));}
     else{M z;for(int i=0;i<3;i++)for(int j=0;j<3;j++)z.a[i][j]=a->c[i]*conj(b->c[j]);q=mm(U[x][d],z);}
     F=ta(q);for(int i=0;i<9;i++)E(F,i)*=2*et[x][d];
     if(beta!=0){M s;memset(&s,0,sizeof s);for(int n=0;n<4;n++)if(n!=d){M a1=mm(mm(U[y][n],dg(U[up[x][n]][d])),dg(U[x][n]));int z=dn[x][n];M a2=mm(mm(dg(U[up[z][d]][n]),dg(U[z][d])),U[z][n]);for(int i=0;i<9;i++)E(s,i)+=E(a1,i)+E(a2,i);}
      M G=ta(mm(U[x][d],s));for(int i=0;i<9;i++)E(F,i)-=beta/3*E(G,i);}
     for(int i=0;i<9;i++)E(p[x][d],i)+=.5*w*E(F,i);}
   if(k<2*S)for(int x=0;x<V;x++)for(int d=0;d<4;d++){U[x][d]=mm(ex(p[x][d],.5*e),U[x][d]);uni(&U[x][d]);}}
  for(int x=0;x<V;x++)for(int d=0;d<4;d++)for(int k=0;k<9;k++)H1+=creal(E(p[x][d],k)*conj(E(p[x][d],k)));
  double pl=plak();H1-=beta/3*pl;cg(x_,ph,0,1e-9);for(int x=0;x<V;x++)if(!par[x])for(int c=0;c<3;c++)H1+=creal(conj(ph[x].c[c])*x_[x].c[c]);
  double dH=H1-H0;int ok=tr<TH/3||dH<0||drand48()<exp(-dH);if(!ok){memcpy(U,O,sizeof(M)*4*V);pl=plak();}
  if(tr>=TH){double P[64]={0},Q[64]={0};int ns=4;for(int k=0;k<ns;k++){int s=(int)(drand48()*V),Pt=par[s];
    for(int c=0;c<3;c++){W*b=tmp;memset(b,0,sizeof(W)*V);b[s].c[c]=1;cg(x_,b,Pt,1e-8);D(R,x_,!Pt);for(int x=0;x<V;x++){double q=0;for(int i=0;i<3;i++){C z=par[x]==Pt?m2*x_[x].c[i]:R[x].c[i];q+=creal(z*conj(z));}
      int t=(X[x][3]-X[s][3]+T)%T;P[t]+=q/ns;double f=0;for(int i=0;i<3;i++)f+=((X[x][i]-X[s][i])&1)?-1:1;Q[t]+=q*f/3/ns;}}}
   double cc=0;for(int t=0;t<T;t++)cc+=P[t];printf("%.6f %.5f %d %.6f",pl/(18.*V),exp(-dH),ok,2*m2*cc);for(int t=0;t<T;t++)printf(" %.6e",P[t]);for(int t=0;t<T;t++)printf(" %.6e",Q[t]);printf("\n");fflush(stdout);}
 }}
