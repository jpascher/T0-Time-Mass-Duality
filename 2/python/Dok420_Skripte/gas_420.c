/* Durchflug zweier Haufen mit Gas (Dok. 420). Schwerkraft wie in durchflug_418.c (Baum nach Barnes und Hut, Quadrupole, Leapfrog). Das Gas sind Teilchen mit
   geglaetteter Dichte (SPH in der Entropieform nach Springel & Hernquist 2002), kuenstliche Zaehigkeit nach Monaghan mit Schalter nach Balsara; Gamma = 5/3, keine Kuehlung.
   Einheiten kpc, km/s, Sonnenmassen. Ein Teilchen ist Gas, wenn seine Entropie A = P/rho^Gamma groesser als null ist.
   gcc -O3 -march=native -ffast-math -fopenmp -o gas gas_420.c -lm
   ./gas anfang.bin zielordner dt(Mrd. Jahre) schritte glaettung(kpc) oeffnung jeder ab daempfung(Mrd. Jahre, 0 = keine) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>
#define G 4.30091e-6
#define GA (5./3.)
#define SIG 2.5464790894703255f
#define NSPH 64.
typedef struct {double cx,cy,cz,s,m,x,y,z,q[6]; float b[6],g[6],hm; int a,n,ng,k[8],leaf; double d;} Node;
static int N; static double *px,*py,*pz,*vx,*vy,*vz,*wx,*wy,*wz,*ax,*ay,*az,*ms,*A,*dA,*dO,*hs,*rho,*pr,*cs,*bal; static int *id;
static Node *T; static int nT,capT; static uint64_t *key; static int *ord; static double L,ox,eps2,theta; static int NL=16;
static uint64_t spread(uint64_t v){v&=0x1fffff; v=(v|v<<32)&0x1f00000000ffffULL; v=(v|v<<16)&0x1f0000ff0000ffULL; v=(v|v<<8)&0x100f00f00f00f00fULL; v=(v|v<<4)&0x10c30c30c30c30c3ULL; v=(v|v<<2)&0x1249249249249249ULL; return v;}
static void rsort(void){ static uint64_t *k2=0; static int *o2=0; if(!k2){k2=malloc(8*(size_t)N);o2=malloc(4*(size_t)N);} for(int p=0;p<6;p++){int sh=11*p; size_t c[2049]; memset(c,0,sizeof c); for(int i=0;i<N;i++)c[((key[i]>>sh)&2047)+1]++; for(int i=0;i<2048;i++)c[i+1]+=c[i]; for(int i=0;i<N;i++){size_t q=c[(key[i]>>sh)&2047]++; k2[q]=key[i];o2[q]=ord[i];} uint64_t*t=key;key=k2;k2=t; int*u=ord;ord=o2;o2=u; } }
static double *tmp; static int *tmpi;
static void perm(double*a){ for(int i=0;i<N;i++)tmp[i]=a[ord[i]]; memcpy(a,tmp,8*(size_t)N); }
static void leer(float*b){b[0]=b[2]=b[4]=1e30f;b[1]=b[3]=b[5]=-1e30f;}
static void dazu(float*b,int i){ if(px[i]<b[0])b[0]=px[i]; if(px[i]>b[1])b[1]=px[i]; if(py[i]<b[2])b[2]=py[i]; if(py[i]>b[3])b[3]=py[i]; if(pz[i]<b[4])b[4]=pz[i]; if(pz[i]>b[5])b[5]=pz[i]; }
static int build(int a,int n,int lev,double cx,double cy,double cz,double s){
  if(nT>=capT){fprintf(stderr,"Baum voll\n");exit(1);} int me=nT++; Node*t=&T[me]; t->cx=cx;t->cy=cy;t->cz=cz;t->s=s;t->a=a;t->n=n; for(int i=0;i<8;i++)t->k[i]=-1; t->leaf=(n<=NL||lev>=20);
  if(!t->leaf){ int sh=3*(20-lev); int b=a; for(int c=0;c<8;c++){ int lo=b,hi=a+n; while(lo<hi){int md=(lo+hi)/2; if(((key[md]>>sh)&7)<=(uint64_t)c)lo=md+1; else hi=md;} if(lo>b){double h=s/4; int ch=build(b,lo-b,lev+1,cx+((c&4)?h:-h),cy+((c&2)?h:-h),cz+((c&1)?h:-h),s/2); T[me].k[c]=ch;} b=lo; } }
  t=&T[me]; double m=0,x=0,y=0,z=0; leer(t->b); leer(t->g); t->ng=0; t->hm=0;
  if(t->leaf){ for(int i=a;i<a+n;i++){m+=ms[i];x+=ms[i]*px[i];y+=ms[i]*py[i];z+=ms[i]*pz[i]; dazu(t->b,i); if(A[i]>0){t->ng++; dazu(t->g,i); if(hs[i]>t->hm)t->hm=hs[i];}} }
  else for(int c=0;c<8;c++)if(t->k[c]>=0){Node*q=&T[t->k[c]]; m+=q->m;x+=q->m*q->x;y+=q->m*q->y;z+=q->m*q->z; t->ng+=q->ng; if(q->hm>t->hm)t->hm=q->hm; for(int j=0;j<6;j+=2){ if(q->g[j]<t->g[j])t->g[j]=q->g[j]; if(q->g[j+1]>t->g[j+1])t->g[j+1]=q->g[j+1]; }}
  x/=m;y/=m;z/=m; t->m=m;t->x=x;t->y=y;t->z=z; double q[6]={0,0,0,0,0,0};
  if(t->leaf){ for(int i=a;i<a+n;i++){double dx=px[i]-x,dy=py[i]-y,dz=pz[i]-z,r2=dx*dx+dy*dy+dz*dz; q[0]+=ms[i]*(3*dx*dx-r2);q[1]+=ms[i]*(3*dy*dy-r2);q[2]+=ms[i]*(3*dz*dz-r2);q[3]+=ms[i]*3*dx*dy;q[4]+=ms[i]*3*dx*dz;q[5]+=ms[i]*3*dy*dz;} }
  else for(int c=0;c<8;c++)if(t->k[c]>=0){Node*p=&T[t->k[c]]; double dx=p->x-x,dy=p->y-y,dz=p->z-z,r2=dx*dx+dy*dy+dz*dz; q[0]+=p->q[0]+p->m*(3*dx*dx-r2);q[1]+=p->q[1]+p->m*(3*dy*dy-r2);q[2]+=p->q[2]+p->m*(3*dz*dz-r2);q[3]+=p->q[3]+p->m*3*dx*dy;q[4]+=p->q[4]+p->m*3*dx*dz;q[5]+=p->q[5]+p->m*3*dy*dz;}
  memcpy(t->q,q,sizeof q); t->d=sqrt((x-cx)*(x-cx)+(y-cy)*(y-cy)+(z-cz)*(z-cz)); return me; }
static float dist2(const float*a,const float*b){ float s=0; for(int j=0;j<6;j+=2){ float d=0; if(a[j]>b[j+1])d=a[j]-b[j+1]; else if(b[j]>a[j+1])d=b[j]-a[j+1]; s+=d*d; } return s; }
static int nachbarn(const Node*g,float R,int beide,int*li,int cap){ int st[1024],sp=0,n=0; st[sp++]=0; while(sp){ const Node*t=&T[st[--sp]]; if(!t->ng)continue; float r=R; if(beide&&t->hm>r)r=t->hm; if(dist2(g->g,t->g)>r*r)continue; if(t->leaf){ for(int i=t->a;i<t->a+t->n;i++)if(A[i]>0){ if(n>=cap){fprintf(stderr,"zu viele Nachbarn\n");exit(1);} li[n++]=i; } } else for(int c=0;c<8;c++)if(t->k[c]>=0)st[sp++]=t->k[c]; } return n; }
static double dtmin; static int NG;
static void kraft(void){
  double x0=1e30,x1=-1e30; for(int i=0;i<N;i++){ if(px[i]<x0)x0=px[i]; if(px[i]>x1)x1=px[i]; if(py[i]<x0)x0=py[i]; if(py[i]>x1)x1=py[i]; if(pz[i]<x0)x0=pz[i]; if(pz[i]>x1)x1=pz[i]; }
  L=(x1-x0)*1.0001+1e-9; ox=x0; double f=2097151.0/L;
  #pragma omp parallel for
  for(int i=0;i<N;i++){ key[i]=spread((uint64_t)((px[i]-ox)*f))<<2|spread((uint64_t)((py[i]-ox)*f))<<1|spread((uint64_t)((pz[i]-ox)*f)); ord[i]=i; }
  rsort(); { double*P[]={px,py,pz,vx,vy,vz,wx,wy,wz,ms,A,hs,dO}; for(int j=0;j<13;j++)perm(P[j]); } for(int i=0;i<N;i++)tmpi[i]=id[ord[i]]; memcpy(id,tmpi,4*(size_t)N);
  nT=0; build(0,N,0,ox+L/2,ox+L/2,ox+L/2,L);
  static int *lf=0; if(!lf)lf=malloc(4*(size_t)capT); int nl=0; for(int i=0;i<nT;i++)if(T[i].leaf)lf[nl++]=i;
  #pragma omp parallel
  { int cap=400000; float *B_[20]; for(int j=0;j<20;j++)B_[j]=malloc(4*(size_t)cap); float *cx=B_[0],*cy=B_[1],*cz=B_[2],*cm=B_[3],*q0=B_[4],*q1=B_[5],*q2=B_[6],*q3=B_[7],*q4=B_[8],*q5=B_[9],*sx=B_[10],*sy=B_[11],*sz=B_[12],*sm=B_[13],*ux=B_[14],*uy=B_[15],*uz=B_[16],*z1=B_[17]; int st[1024]; int*li=malloc(4*(size_t)cap),*l2=malloc(4*(size_t)cap);
    #pragma omp for schedule(dynamic,64)
    for(int l=0;l<nl;l++){ Node*g=&T[lf[l]]; double gx=.5*(g->b[0]+g->b[1]),gy=.5*(g->b[2]+g->b[3]),gz=.5*(g->b[4]+g->b[5]),hx=.5*(g->b[1]-g->b[0]),hy=.5*(g->b[3]-g->b[2]),hz=.5*(g->b[5]-g->b[4]); int nc=0,np=0,sp=0; st[sp++]=0;
      while(sp){ Node*t=&T[st[--sp]]; double dx=fabs(t->x-gx)-hx,dy=fabs(t->y-gy)-hy,dz=fabs(t->z-gz)-hz; if(dx<0)dx=0; if(dy<0)dy=0; if(dz<0)dz=0; double r2=dx*dx+dy*dy+dz*dz,ro=t->s/theta+t->d;
        if(r2>ro*ro){ cx[nc]=t->x-gx;cy[nc]=t->y-gy;cz[nc]=t->z-gz;cm[nc]=t->m; q0[nc]=t->q[0];q1[nc]=t->q[1];q2[nc]=t->q[2];q3[nc]=t->q[3];q4[nc]=t->q[4];q5[nc]=t->q[5]; nc++; }
        else if(t->leaf){ for(int i=t->a;i<t->a+t->n;i++){sx[np]=px[i]-gx;sy[np]=py[i]-gy;sz[np]=pz[i]-gz;sm[np]=ms[i];np++;} }
        else for(int c=0;c<8;c++)if(t->k[c]>=0)st[sp++]=t->k[c]; }
      float e2=eps2;
      for(int i=g->a;i<g->a+g->n;i++){ float X=px[i]-gx,Y=py[i]-gy,Z=pz[i]-gz; float fx=0,fy=0,fz=0;
        #pragma omp simd reduction(+:fx,fy,fz)
        for(int j=0;j<np;j++){ float dx=sx[j]-X,dy=sy[j]-Y,dz=sz[j]-Z,r2=dx*dx+dy*dy+dz*dz+e2,ri=1.f/sqrtf(r2),w=sm[j]*ri*ri*ri; fx+=w*dx;fy+=w*dy;fz+=w*dz; }
        #pragma omp simd reduction(+:fx,fy,fz)
        for(int j=0;j<nc;j++){ float dx=X-cx[j],dy=Y-cy[j],dz=Z-cz[j],r2=dx*dx+dy*dy+dz*dz+e2,ri=1.f/sqrtf(r2),i2=ri*ri,i3=ri*i2,i5=i3*i2; float qx=q0[j]*dx+q3[j]*dy+q4[j]*dz,qy=q3[j]*dx+q1[j]*dy+q5[j]*dz,qz=q4[j]*dx+q5[j]*dy+q2[j]*dz,rq=qx*dx+qy*dy+qz*dz; float w=-cm[j]*i3-2.5f*rq*i5*i2; fx+=w*dx+qx*i5;fy+=w*dy+qy*i5;fz+=w*dz+qz*i5; }
        ax[i]=G*fx;ay[i]=G*fy;az[i]=G*fz; dA[i]=0; } }
    /* Dichte: h so, dass 4/3 pi h^3 rho = NSPH Teilchenmassen; je Teilchen erst die Nachbarn aussieben, dann h suchen */
    #pragma omp for schedule(dynamic,16)
    for(int l=0;l<nl;l++){ Node*g=&T[lf[l]]; if(!g->ng)continue; double gx=.5*(g->g[0]+g->g[1]),gy=.5*(g->g[2]+g->g[3]),gz=.5*(g->g[4]+g->g[5]); float R=0; int n=0;
      for(int i=g->a;i<g->a+g->n;i++)if(A[i]>0){ double h=hs[i],lo=0,hi=1e30; double r_=0,rh=0; float X=px[i]-gx,Y=py[i]-gy,Z=pz[i]-gz,S=0; int m=0;
        for(int it=0;it<60;it++){
          if(h>S){ S=1.15*h; if(S>R){ R=S>1.15*g->hm?S:1.15*g->hm; n=nachbarn(g,R,0,li,cap); for(int k=0;k<n;k++){int q=li[k]; sx[k]=px[q]-gx;sy[k]=py[q]-gy;sz[k]=pz[q]-gz;sm[k]=ms[q];} }
            #pragma omp simd
            for(int k=0;k<n;k++){ float dx=X-sx[k],dy=Y-sy[k],dz=Z-sz[k]; q0[k]=dx*dx+dy*dy+dz*dz; }
            float S2=S*S; m=0; for(int k=0;k<n;k++)if(q0[k]<S2){ q1[m]=q0[k]; q2[m]=sm[k]; l2[m++]=k; }
            #pragma omp simd
            for(int k=0;k<m;k++)q1[k]=sqrtf(q1[k]); }
          float hi_=1/h,s0=0,s1=0;
          #pragma omp simd reduction(+:s0,s1)
          for(int k=0;k<m;k++){ float q=q1[k]*hi_,p=1.f-q; if(p<0)p=0; float w=q<.5f?1.f-6.f*q*q*p:2.f*p*p*p,d=q<.5f?-12.f*q+18.f*q*q:-6.f*p*p; s0+=q2[k]*w; s1+=q2[k]*(3.f*w+q*d); }
          r_=SIG*s0/(h*h*h); rh=-SIG*s1/(h*h*h*h); double Z0=4.18879020478639*h*h*h*r_/ms[i]-NSPH; if(fabs(Z0)<.2)break; if(Z0>0)hi=h; else lo=h;
          double d=4.18879020478639*(3*h*h*r_+h*h*h*rh)/ms[i],hn=d>0?h-Z0/d:h*(Z0>0?.8:1.25); if(hn<.6*h)hn=.6*h; if(hn>1.5*h)hn=1.5*h; if(hn<=lo||hn>=hi)hn=hi<1e29?.5*(lo+hi):1.3*h; h=hn; }
        hs[i]=h; rho[i]=r_; double fo=1/(1+h*rh/(3*r_)); double P=A[i]*pow(r_,GA); pr[i]=fo*P/(r_*r_); cs[i]=sqrt(GA*P/r_);
        for(int k=0;k<m;k++){ int q=li[l2[k]]; cx[k]=X-sx[l2[k]];cy[k]=Y-sy[l2[k]];cz[k]=Z-sz[l2[k]]; ux[k]=wx[q];uy[k]=wy[q];uz[k]=wz[q]; }
        float dv=0,c1=0,c2=0,c3=0,hi_=1/h; float U=wx[i],Vv=wy[i],Ww=wz[i];
        #pragma omp simd reduction(+:dv,c1,c2,c3)
        for(int k=0;k<m;k++){ float r=q1[k]+1e-9f,q=r*hi_,p=1.f-q; if(p<0)p=0; float d=q2[k]*(q<.5f?-12.f*q+18.f*q*q:-6.f*p*p)/r; float a=U-ux[k],b=Vv-uy[k],c=Ww-uz[k]; dv-=d*(a*cx[k]+b*cy[k]+c*cz[k]); c1+=d*(b*cz[k]-c*cy[k]); c2+=d*(c*cx[k]-a*cz[k]); c3+=d*(a*cy[k]-b*cx[k]); }
        double k=SIG/(h*h*h*h)/r_*fo; dv*=k; double cu=k*sqrt(c1*c1+c2*c2+c3*c3); bal[i]=fabs(dv)/(fabs(dv)+cu+1e-4*cs[i]/h); } }
    /* Baum kennt neue h */
    #pragma omp single
    { for(int i=nT-1;i>=0;i--){ Node*t=&T[i]; float h=0; if(t->leaf){ for(int j=t->a;j<t->a+t->n;j++)if(A[j]>0&&hs[j]>h)h=hs[j]; } else for(int c=0;c<8;c++)if(t->k[c]>=0&&T[t->k[c]].hm>h)h=T[t->k[c]].hm; t->hm=h; } dtmin=1e30; }
    /* Druck und Zaehigkeit */
    #pragma omp for schedule(dynamic,16) reduction(min:dtmin)
    for(int l=0;l<nl;l++){ Node*g=&T[lf[l]]; if(!g->ng)continue; double gx=.5*(g->g[0]+g->g[1]),gy=.5*(g->g[2]+g->g[3]),gz=.5*(g->g[4]+g->g[5]); int n=nachbarn(g,g->hm,1,li,cap);
      for(int j=0;j<n;j++){int k=li[j]; sx[j]=px[k]-gx;sy[j]=py[k]-gy;sz[j]=pz[k]-gz;sm[j]=hs[k]*hs[k];}
      for(int i=g->a;i<g->a+g->n;i++)if(A[i]>0){ float X=px[i]-gx,Y=py[i]-gy,Z=pz[i]-gz,U=wx[i],Vv=wy[i],Ww=wz[i],h2=hs[i]*hs[i],hi_=1/hs[i],Pi=pr[i],Ri=rho[i],Ci=cs[i],Bi=bal[i],k0=SIG*hi_*hi_*hi_*hi_; float fx=0,fy=0,fz=0,e=0,vs=0; int m=0;
        #pragma omp simd
        for(int j=0;j<n;j++){ float dx=X-sx[j],dy=Y-sy[j],dz=Z-sz[j]; q0[j]=dx*dx+dy*dy+dz*dz; }
        for(int j=0;j<n;j++)if(q0[j]<h2||q0[j]<sm[j]){ int k=li[j]; cx[m]=X-sx[j];cy[m]=Y-sy[j];cz[m]=Z-sz[j];cm[m]=q0[j];ux[m]=wx[k];uy[m]=wy[k];uz[m]=wz[k];q1[m]=ms[k];q2[m]=1/hs[k];q3[m]=pr[k];q4[m]=rho[k];q5[m]=cs[k];z1[m]=bal[k];m++; }
        #pragma omp simd reduction(+:fx,fy,fz,e) reduction(max:vs)
        for(int j=0;j<m;j++){ float dx=cx[j],dy=cy[j],dz=cz[j],r=sqrtf(cm[j])+1e-9f,q=r*hi_,p=1.f-q; if(p<0)p=0; float d=k0*(q<.5f?-12.f*q+18.f*q*q:-6.f*p*p); float hj=q2[j],o=r*hj,s=1.f-o; if(s<0)s=0; float D=SIG*hj*hj*hj*hj*(o<.5f?-12.f*o+18.f*o*o:-6.f*s*s);
          float w=((U-ux[j])*dx+(Vv-uy[j])*dy+(Ww-uz[j])*dz)/r; if(w>0)w=0; float v=Ci+q5[j]-3.f*w, pi_=-.5f*v*w/(.5f*(Ri+q4[j]))*.5f*(Bi+z1[j]); float mw=.5f*(d+D); float F=-q1[j]*(Pi*d+q3[j]*D+pi_*mw)/r; fx+=F*dx;fy+=F*dy;fz+=F*dz; e+=q1[j]*pi_*w*mw; if(v>vs)vs=v; }
        ax[i]+=fx;ay[i]+=fy;az[i]+=fz; dA[i]=.5*(GA-1)/pow(Ri,GA-1)*e; double t=.3*hs[i]/(vs+1e-9); if(t<dtmin)dtmin=t; } }
    for(int j=0;j<20;j++){free(B_[j]);} free(li); free(l2); } }
static void schreib(const char*dir,int s,double t){ char f[512]; sprintf(f,"%s/s%05d.bin",dir,s); FILE*o=fopen(f,"wb"); fwrite(&t,8,1,o); float *b=malloc(36*(size_t)N); double*P[]={px,py,pz,vx,vy,vz,A,rho,hs}; for(int i=0;i<N;i++)for(int j=0;j<9;j++)b[9*(size_t)id[i]+j]=(j>6&&A[i]<=0)?0:P[j][i]; fwrite(b,4,9*(size_t)N,o); free(b); fclose(o); }
static long us=0;
static void bilanz(int s,double t,double w0){ double K=0,U=0,p[3]={0,0,0}; for(int i=0;i<N;i++){K+=.5*ms[i]*(vx[i]*vx[i]+vy[i]*vy[i]+vz[i]*vz[i]); if(A[i]>0)U+=ms[i]*A[i]*pow(rho[i],GA-1)/(GA-1); p[0]+=ms[i]*vx[i];p[1]+=ms[i]*vy[i];p[2]+=ms[i]*vz[i];} printf("%d %.4f Schritte %ld Bewegung %.5e Waerme %.5e Impuls %.2e %.2e %.2e  kleinster Schritt %.5f  %.1f s\n",s,t,us,K,U,p[0],p[1],p[2],dtmin*.9777922,omp_get_wtime()-w0); fflush(stdout); }
int main(int c,char**v){
  FILE*f=fopen(v[1],"rb"); if(!f)return 1; int32_t n; if(fread(&n,4,1,f)!=1)return 1; N=n; double**Z[]={&px,&py,&pz,&vx,&vy,&vz,&ms,&A,&hs}; for(int i=0;i<9;i++){*Z[i]=malloc(8*(size_t)N); if(fread(*Z[i],8,N,f)!=(size_t)N)return 1;} fclose(f);
  double**Y[]={&ax,&ay,&az,&wx,&wy,&wz,&dA,&rho,&pr,&cs,&bal,&tmp,&dO}; for(int i=0;i<13;i++)*Y[i]=calloc(N,8); id=malloc(4*(size_t)N);for(int i=0;i<N;i++){id[i]=i; if(A[i]>0)NG++;} key=malloc(8*(size_t)N);ord=malloc(4*(size_t)N);tmpi=malloc(4*(size_t)N); capT=N*2+1000; T=malloc(sizeof(Node)*(size_t)capT);
  double dt=atof(v[3])/0.9777922; int S=atoi(v[4]); double e=atof(v[5]); eps2=e*e; theta=atof(v[6]); int je=atoi(v[7]),ab=atoi(v[8]); double tau=atof(v[9])/0.9777922,w0=omp_get_wtime();
  memcpy(wx,vx,8*(size_t)N);memcpy(wy,vy,8*(size_t)N);memcpy(wz,vz,8*(size_t)N); kraft(); if(ab==0)schreib(v[2],0,0.); bilanz(0,0,w0);
  for(int s=1;s<=S;s++){ double offen=dt; const double D0=dt;
    while(offen>1e-9*D0){ double q=dtmin<D0?dtmin:D0; int n=(int)ceil(offen/q-1e-6); if(n<1)n=1; if(n>200)n=200; double dt=offen/n; offen-=dt; us++;      /* so viele Teilschritte, wie das Gas verlangt */
      #pragma omp parallel for
      for(int i=0;i<N;i++){ vx[i]+=.5*dt*ax[i];vy[i]+=.5*dt*ay[i];vz[i]+=.5*dt*az[i]; px[i]+=dt*vx[i];py[i]+=dt*vy[i];pz[i]+=dt*vz[i]; wx[i]=vx[i]+.5*dt*ax[i];wy[i]=vy[i]+.5*dt*ay[i];wz[i]=vz[i]+.5*dt*az[i]; if(A[i]>0)A[i]+=dt*dA[i]; dO[i]=dA[i]; }
      kraft();
      #pragma omp parallel for
      for(int i=0;i<N;i++){ vx[i]+=.5*dt*ax[i];vy[i]+=.5*dt*ay[i];vz[i]+=.5*dt*az[i]; if(A[i]>0)A[i]+=.5*dt*(dA[i]-dO[i]); if(tau>0&&A[i]>0){ double q=exp(-dt/tau); vx[i]*=q;vy[i]*=q;vz[i]*=q; } } }
    double t=s*atof(v[3]); if(s>=ab&&s%je==0)schreib(v[2],s,t); if(s%25==0||s==S)bilanz(s,t,w0); }
  return 0; }
