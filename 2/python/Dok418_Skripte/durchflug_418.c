/* Durchflug zweier Hoefe aus stossfreier Ladung (Dok. 418): Schwerkraft mit dem Baumverfahren nach Barnes und Hut, Quadrupole, Leapfrog.
   Einheiten kpc, km/s, Sonnenmassen. Wird von durchflug_418.py uebersetzt und aufgerufen:
   gcc -O3 -march=native -ffast-math -fopenmp -o baum durchflug_418.c -lm
   ./baum anfang.bin zielordner dt(Mrd. Jahre) schritte glaettung(kpc) oeffnung jeder ab [probe] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>
#define G 4.30091e-6
typedef struct {double cx,cy,cz,s,m,x,y,z,q[6]; float bx0,bx1,by0,by1,bz0,bz1; int a,n,k[8],leaf; double d;} Node;
static int N; static double *px,*py,*pz,*vx,*vy,*vz,*ax,*ay,*az,*ms; static int *id;
static Node *T; static int nT,capT; static uint64_t *key; static int *ord; static double L,ox,oy,oz; static double eps2,theta; static int NL=16;
static uint64_t spread(uint64_t v){v&=0x1fffff; v=(v|v<<32)&0x1f00000000ffffULL; v=(v|v<<16)&0x1f0000ff0000ffULL; v=(v|v<<8)&0x100f00f00f00f00fULL; v=(v|v<<4)&0x10c30c30c30c30c3ULL; v=(v|v<<2)&0x1249249249249249ULL; return v;}
static void rsort(void){ static uint64_t *k2=0; static int *o2=0; if(!k2){k2=malloc(8*(size_t)N);o2=malloc(4*(size_t)N);} for(int p=0;p<6;p++){int sh=11*p; size_t c[2049]; memset(c,0,sizeof c); for(int i=0;i<N;i++)c[((key[i]>>sh)&2047)+1]++; for(int i=0;i<2048;i++)c[i+1]+=c[i]; for(int i=0;i<N;i++){size_t q=c[(key[i]>>sh)&2047]++; k2[q]=key[i];o2[q]=ord[i];} uint64_t*t=key;key=k2;k2=t; int*u=ord;ord=o2;o2=u; } }
static double *tmp; static int *tmpi;
static void perm(double*a){ for(int i=0;i<N;i++)tmp[i]=a[ord[i]]; memcpy(a,tmp,8*(size_t)N); }
static int build(int a,int n,int lev,double cx,double cy,double cz,double s){
  if(nT>=capT){fprintf(stderr,"Baum voll\n");exit(1);} int me=nT++; Node*t=&T[me]; t->cx=cx;t->cy=cy;t->cz=cz;t->s=s;t->a=a;t->n=n; for(int i=0;i<8;i++)t->k[i]=-1; t->leaf=(n<=NL||lev>=20);
  if(!t->leaf){ int sh=3*(20-lev); int b=a; for(int c=0;c<8;c++){ int lo=b,hi=a+n; while(lo<hi){int md=(lo+hi)/2; if(((key[md]>>sh)&7)<=(uint64_t)c)lo=md+1; else hi=md;} if(lo>b){double h=s/4; int ch=build(b,lo-b,lev+1,cx+((c&4)?h:-h),cy+((c&2)?h:-h),cz+((c&1)?h:-h),s/2); T[me].k[c]=ch;} b=lo; } }
  t=&T[me]; double m=0,x=0,y=0,z=0;
  double X0=1e30,X1=-1e30,Y0=1e30,Y1=-1e30,Z0=1e30,Z1=-1e30;
  if(t->leaf){ for(int i=a;i<a+n;i++){m+=ms[i];x+=ms[i]*px[i];y+=ms[i]*py[i];z+=ms[i]*pz[i]; if(px[i]<X0)X0=px[i]; if(px[i]>X1)X1=px[i]; if(py[i]<Y0)Y0=py[i]; if(py[i]>Y1)Y1=py[i]; if(pz[i]<Z0)Z0=pz[i]; if(pz[i]>Z1)Z1=pz[i];} }
  else for(int c=0;c<8;c++)if(t->k[c]>=0){Node*q=&T[t->k[c]]; m+=q->m;x+=q->m*q->x;y+=q->m*q->y;z+=q->m*q->z;}
  x/=m;y/=m;z/=m; t->m=m;t->x=x;t->y=y;t->z=z; double q[6]={0,0,0,0,0,0};
  if(t->leaf){ for(int i=a;i<a+n;i++){double dx=px[i]-x,dy=py[i]-y,dz=pz[i]-z,r2=dx*dx+dy*dy+dz*dz; q[0]+=ms[i]*(3*dx*dx-r2);q[1]+=ms[i]*(3*dy*dy-r2);q[2]+=ms[i]*(3*dz*dz-r2);q[3]+=ms[i]*3*dx*dy;q[4]+=ms[i]*3*dx*dz;q[5]+=ms[i]*3*dy*dz;} }
  else for(int c=0;c<8;c++)if(t->k[c]>=0){Node*p=&T[t->k[c]]; double dx=p->x-x,dy=p->y-y,dz=p->z-z,r2=dx*dx+dy*dy+dz*dz; q[0]+=p->q[0]+p->m*(3*dx*dx-r2);q[1]+=p->q[1]+p->m*(3*dy*dy-r2);q[2]+=p->q[2]+p->m*(3*dz*dz-r2);q[3]+=p->q[3]+p->m*3*dx*dy;q[4]+=p->q[4]+p->m*3*dx*dz;q[5]+=p->q[5]+p->m*3*dy*dz;}
  memcpy(t->q,q,sizeof q); t->d=sqrt((x-cx)*(x-cx)+(y-cy)*(y-cy)+(z-cz)*(z-cz)); t->bx0=X0;t->bx1=X1;t->by0=Y0;t->by1=Y1;t->bz0=Z0;t->bz1=Z1; return me; }
static double npc,npp;
static void kraft(void){
  double x0=1e30,x1=-1e30; for(int i=0;i<N;i++){ if(px[i]<x0)x0=px[i]; if(px[i]>x1)x1=px[i]; if(py[i]<x0)x0=py[i]; if(py[i]>x1)x1=py[i]; if(pz[i]<x0)x0=pz[i]; if(pz[i]>x1)x1=pz[i]; }
  L=(x1-x0)*1.0001+1e-9; ox=x0; double f=2097151.0/L;
  #pragma omp parallel for
  for(int i=0;i<N;i++){ key[i]=spread((uint64_t)((px[i]-ox)*f))<<2|spread((uint64_t)((py[i]-ox)*f))<<1|spread((uint64_t)((pz[i]-ox)*f)); ord[i]=i; }
  rsort(); perm(px);perm(py);perm(pz);perm(vx);perm(vy);perm(vz);perm(ms); for(int i=0;i<N;i++)tmpi[i]=id[ord[i]]; memcpy(id,tmpi,4*(size_t)N);
  nT=0; build(0,N,0,ox+L/2,ox+L/2,ox+L/2,L); npc=npp=0;
  static int *lf=0; if(!lf)lf=malloc(4*(size_t)capT); int nl=0; for(int i=0;i<nT;i++)if(T[i].leaf)lf[nl++]=i;
  #pragma omp parallel reduction(+:npc,npp)
  { int cap=200000; float *cx=malloc(4*cap),*cy=malloc(4*cap),*cz=malloc(4*cap),*cm=malloc(4*cap),*q0=malloc(4*cap),*q1=malloc(4*cap),*q2=malloc(4*cap),*q3=malloc(4*cap),*q4=malloc(4*cap),*q5=malloc(4*cap),*sx=malloc(4*cap),*sy=malloc(4*cap),*sz=malloc(4*cap),*sm=malloc(4*cap); int st[1024];
    #pragma omp for schedule(dynamic,64)
    for(int l=0;l<nl;l++){ Node*g=&T[lf[l]]; double gx=.5*(g->bx0+g->bx1),gy=.5*(g->by0+g->by1),gz=.5*(g->bz0+g->bz1),hx=.5*(g->bx1-g->bx0),hy=.5*(g->by1-g->by0),hz=.5*(g->bz1-g->bz0); int nc=0,np=0,sp=0; st[sp++]=0;
      while(sp){ Node*t=&T[st[--sp]]; double dx=fabs(t->x-gx)-hx,dy=fabs(t->y-gy)-hy,dz=fabs(t->z-gz)-hz; if(dx<0)dx=0; if(dy<0)dy=0; if(dz<0)dz=0; double r2=dx*dx+dy*dy+dz*dz,ro=t->s/theta+t->d;
        if(r2>ro*ro){ cx[nc]=t->x-gx;cy[nc]=t->y-gy;cz[nc]=t->z-gz;cm[nc]=t->m; q0[nc]=t->q[0];q1[nc]=t->q[1];q2[nc]=t->q[2];q3[nc]=t->q[3];q4[nc]=t->q[4];q5[nc]=t->q[5]; nc++; }
        else if(t->leaf){ for(int i=t->a;i<t->a+t->n;i++){sx[np]=px[i]-gx;sy[np]=py[i]-gy;sz[np]=pz[i]-gz;sm[np]=ms[i];np++;} }
        else for(int c=0;c<8;c++)if(t->k[c]>=0)st[sp++]=t->k[c]; }
      npc+=(double)nc*g->n; npp+=(double)np*g->n; float e2=eps2;
      for(int i=g->a;i<g->a+g->n;i++){ float X=px[i]-gx,Y=py[i]-gy,Z=pz[i]-gz; float fx=0,fy=0,fz=0;
        #pragma omp simd reduction(+:fx,fy,fz)
        for(int j=0;j<np;j++){ float dx=sx[j]-X,dy=sy[j]-Y,dz=sz[j]-Z,r2=dx*dx+dy*dy+dz*dz+e2,ri=1.f/sqrtf(r2),w=sm[j]*ri*ri*ri; fx+=w*dx;fy+=w*dy;fz+=w*dz; }
        #pragma omp simd reduction(+:fx,fy,fz)
        for(int j=0;j<nc;j++){ float dx=X-cx[j],dy=Y-cy[j],dz=Z-cz[j],r2=dx*dx+dy*dy+dz*dz+e2,ri=1.f/sqrtf(r2),i2=ri*ri,i3=ri*i2,i5=i3*i2; float qx=q0[j]*dx+q3[j]*dy+q4[j]*dz,qy=q3[j]*dx+q1[j]*dy+q5[j]*dz,qz=q4[j]*dx+q5[j]*dy+q2[j]*dz,rq=qx*dx+qy*dy+qz*dz; float w=-cm[j]*i3-2.5f*rq*i5*i2; fx+=w*dx+qx*i5;fy+=w*dy+qy*i5;fz+=w*dz+qz*i5; }
        ax[i]=G*fx;ay[i]=G*fy;az[i]=G*fz; } }
    free(cx);free(cy);free(cz);free(cm);free(q0);free(q1);free(q2);free(q3);free(q4);free(q5);free(sx);free(sy);free(sz);free(sm); } }
static void schreib(const char*dir,int s,double t){ char f[512]; sprintf(f,"%s/s%05d.bin",dir,s); FILE*o=fopen(f,"wb"); fwrite(&t,8,1,o); float *b=malloc(12*(size_t)N); for(int i=0;i<N;i++){b[3*(size_t)id[i]]=px[i];b[3*(size_t)id[i]+1]=py[i];b[3*(size_t)id[i]+2]=pz[i];} fwrite(b,4,3*(size_t)N,o); free(b); fclose(o); }
int main(int c,char**v){ // anfang.bin ziel dt(Gyr) schritte eps theta jeder ab
  FILE*f=fopen(v[1],"rb"); if(!f)return 1; int32_t n; if(fread(&n,4,1,f)!=1)return 1; N=n; double**A[]={&px,&py,&pz,&vx,&vy,&vz,&ms}; for(int i=0;i<7;i++){*A[i]=malloc(8*(size_t)N); if(fread(*A[i],8,N,f)!=(size_t)N)return 1;} fclose(f);
  ax=malloc(8*(size_t)N);ay=malloc(8*(size_t)N);az=malloc(8*(size_t)N);id=malloc(4*(size_t)N);for(int i=0;i<N;i++)id[i]=i; key=malloc(8*(size_t)N);ord=malloc(4*(size_t)N);tmp=malloc(8*(size_t)N);tmpi=malloc(4*(size_t)N); capT=N*2+1000; T=malloc(sizeof(Node)*(size_t)capT);
  double dt=atof(v[3])/0.9777922,t=0; int S=atoi(v[4]); double e=atof(v[5]); eps2=e*e; theta=atof(v[6]); int je=atoi(v[7]),ab=atoi(v[8]); double w0=omp_get_wtime();
  if(c>9){ // Probe gegen direkte Summe
    kraft(); double s=0,sm=0; int K=2000; double*er=malloc(8*K);
    #pragma omp parallel for
    for(int k=0;k<K;k++){int i=(int)((double)k*N/K); double X=0,Y=0,Z=0; for(int j=0;j<N;j++){double dx=px[j]-px[i],dy=py[j]-py[i],dz=pz[j]-pz[i],r2=dx*dx+dy*dy+dz*dz+eps2,w=ms[j]/(r2*sqrt(r2)); X+=w*dx;Y+=w*dy;Z+=w*dz;} X*=G;Y*=G;Z*=G; er[k]=sqrt(((ax[i]-X)*(ax[i]-X)+(ay[i]-Y)*(ay[i]-Y)+(az[i]-Z)*(az[i]-Z))/(X*X+Y*Y+Z*Z)); }
    for(int k=0;k<K;k++){s+=er[k]; if(er[k]>sm)sm=er[k];} printf("Kraftfehler im Mittel %.2e, groesster %.2e; je Teilchen %.0f Zellen und %.0f Teilchen; %.2f s\n",s/K,sm,npc/N,npp/N,omp_get_wtime()-w0); return 0; }
  kraft(); if(ab==0)schreib(v[2],0,0.);
  for(int s=1;s<=S;s++){ for(int i=0;i<N;i++){vx[i]+=.5*dt*ax[i];vy[i]+=.5*dt*ay[i];vz[i]+=.5*dt*az[i];px[i]+=dt*vx[i];py[i]+=dt*vy[i];pz[i]+=dt*vz[i];} kraft(); for(int i=0;i<N;i++){vx[i]+=.5*dt*ax[i];vy[i]+=.5*dt*ay[i];vz[i]+=.5*dt*az[i];} t=s*atof(v[3]); if(s>=ab&&s%je==0)schreib(v[2],s,t); if(s%50==0){printf("%d %.3f %.1f s\n",s,t,omp_get_wtime()-w0);fflush(stdout);} }
  return 0; }
