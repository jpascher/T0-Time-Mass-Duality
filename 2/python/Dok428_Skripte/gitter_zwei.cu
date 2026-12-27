// gitter_zwei.cu (Dok. 428, Anhang D): R(n) von unten durch zweistufige Mittelung (Luescher/Weisz), baut auf gitter_su3.cu auf (gleicher Ordner;
// Bauen: nvcc -O3 -o gitter_zwei gitter_zwei.cu).
// Zwei Zeitscheiben im Abstand Nt/2 sind eingefroren (ihre Raumkanten). Dazwischen wird 'nin'-mal aufgefrischt und gemittelt; Schleifen auf
// verschiedenen Seiten einer eingefrorenen Scheibe sind dann unabhaengig, das Rauschen des Produkts ist das Produkt der kleinen Reste.
// Aufruf: ./gitter_zwei Ns Nt n nrep ntherm nout nin nmess rho seed aus.bin beta1 beta2 ...      z. B. n=3: 6 8 3 ; n=4: 8 10 4 ; n=5: 10 12 5
// Schleifen: Raumplaketten (3 Ebenen) und Polyakov-Schleifen laengs x,y,z, je unverschmiert und einmal verschmiert (V = (U+rho*Raumklammern)/(1+4rho)).
#define main main_direkt
#include "gitter_su3.cu"
#undef main
#include <cstring>
#define NLEV 2
#define NG (3*NLEV)
#define GR 8                                             // Gruppen je beta fuer die Fehlerrechnung
__device__ __constant__ float RHO;
__device__ inline int nbt(int s){return s/(NS*NS*NS);}
__global__ void updf(C*U,const int*list,int n,int mu,unsigned long long base,unsigned sw,int f1,int f2){
 size_t id=(size_t)blockIdx.x*blockDim.x+threadIdx.x; if(id>=(size_t)n*NR)return; int rep=id%NR,s=list[id/NR]; int t=nbt(s); if(mu<3&&(t==f1||t==f2))return; float be=BETA[rep%NB];
 M S=staple(U,rep,s,mu),V=ld(U,rep,s,mu),W=mul(V,S); Rng g=seed(base,sw*4+mu,(unsigned)(rep+(size_t)NR*s));
 sub(V,W,0,1,be,g,0);sub(V,W,0,2,be,g,0);sub(V,W,1,2,be,g,0); st(U,rep,s,mu,V);}
// verschmierte Raumkanten: Q[rep + NR*(i + 3*(s + VOL*e))], e = 0..8
__device__ inline M ldq(const C*Q,int rep,int s,int i){M m;for(int e=0;e<9;e++)m.e[e]=Q[(size_t)rep+(size_t)NR*(i+3*(s+(size_t)VOL*e))];return m;}
__global__ void glatt(const C*U,C*Q){size_t id=(size_t)blockIdx.x*blockDim.x+threadIdx.x;if(id>=(size_t)NR*VOL*3)return;int rep=id%NR,i=(id/NR)%3,s=(id/NR)/3; M S;for(int e=0;e<9;e++)S.e[e]={0,0}; int si=nb(s,i,1);
 for(int j=0;j<3;j++)if(j!=i){int sj=nb(s,j,1),sd=nb(s,j,-1),sid=nb(si,j,-1); add(S,muld(mul(ld(U,rep,s,j),ld(U,rep,sj,i)),ld(U,rep,si,j))); add(S,mul(dmul(ld(U,rep,sd,j),ld(U,rep,sd,i)),ld(U,rep,sid,j)));}
 M V=ld(U,rep,s,i); float c=1.f/(1.f+4.f*RHO); for(int e=0;e<9;e++)Q[(size_t)rep+(size_t)NR*(i+3*(s+(size_t)VOL*e))]=c*(V.e[e]+RHO*S.e[e]);}
__device__ inline M hol(const C*U,const C*Q,int lev,int rep,int s,int i){return lev?ldq(Q,rep,s,i):ld(U,rep,s,i);}
// A[rep + NR*(s + VOL*(op + NG*C))]: C=0 Realteil, C=1 Imaginaerteil; setz=1 ueberschreibt, sonst wird addiert
__global__ void plak(const C*U,const C*Q,float*A,int lev,int setz){size_t id=(size_t)blockIdx.x*blockDim.x+threadIdx.x;if(id>=(size_t)NR*VOL*3)return;int rep=id%NR,e=(id/NR)%3,s=(id/NR)/3;int i=e==2?1:0,j=e==0?1:2;
 M a=mul(hol(U,Q,lev,rep,s,i),hol(U,Q,lev,rep,nb(s,i,1),j)),b=mul(hol(U,Q,lev,rep,s,j),hol(U,Q,lev,rep,nb(s,j,1),i)); C z={0,0};for(int k=0;k<9;k++)z=z+a.e[k]*cj(b.e[k]);
 size_t o=(size_t)rep+(size_t)NR*(s+(size_t)VOL*(3*lev+e)),d=(size_t)NR*VOL*NG; if(setz){A[o]=z.x;A[o+d]=z.y;}else{A[o]+=z.x;A[o+d]+=z.y;}}
// Polyakov-Schleifen: B[rep + NR*(q + NS*NS*(t + NT*(i + 3*(lev + NLEV*c))))], q = Querplatz, c = 0/1 Real-/Imaginaerteil
__global__ void poly(const C*U,const C*Q,float*B,int lev,int setz){size_t id=(size_t)blockIdx.x*blockDim.x+threadIdx.x;size_t nq=(size_t)NS*NS*NT*3;if(id>=NR*nq)return;int rep=id%NR;size_t r=id/NR;int q=r%(NS*NS),t=(r/(NS*NS))%NT,i=r/((size_t)NS*NS*NT);
 int a=q%NS,b=q/NS; int c[3]; c[i]=0;c[i==0?1:0]=a;c[i==2?1:2]=b; int s=c[0]+NS*(c[1]+NS*(c[2]+NS*t)); M m=hol(U,Q,lev,rep,s,i);int y=nb(s,i,1);for(int k=1;k<NS;k++){m=mul(m,hol(U,Q,lev,rep,y,i));y=nb(y,i,1);}
 C z=m.e[0]+m.e[4]+m.e[8]; size_t o=(size_t)rep+(size_t)NR*(r+nq*lev),d=(size_t)NR*nq*NLEV; if(setz){B[o]=z.x;B[o+d]=z.y;}else{B[o]+=z.x;B[o+d]+=z.y;}}
// D[r + V3*(b + NG*(a + NG*(C + 2*(gr + GR*ib))))] += Sum_{rep in Gruppe} Sum_x A_a(x+r,t2) A_b(x,t1) ; Mi[a + NG*(gr+GR*ib)] += Mittel von (A_a(t1)+A_a(t2))/2 ueber x
__global__ void korr(const float*A,int t1,int t2,double f,double*D){int V3=NS*NS*NS;size_t id=(size_t)blockIdx.x*blockDim.x+threadIdx.x;size_t n1=(size_t)V3*NG*NG*2;if(id>=n1*GR*NB)return;int r=id%V3,b=(id/V3)%NG,a=(id/V3/NG)%NG,c=(id/V3/NG/NG)%2;int gr=(id/n1)%GR,ib=id/n1/GR;
 int rx=r%NS,ry=(r/NS)%NS,rz=r/(NS*NS); double z=0; for(int rep=ib+NB*gr;rep<NR;rep+=NB*GR){ double zz=0; for(int x=0;x<V3;x++){int y=(x%NS+rx)%NS+NS*(((x/NS)%NS+ry)%NS+NS*((x/(NS*NS)+rz)%NS)); size_t o1=(size_t)rep+(size_t)NR*(y+(size_t)V3*t2+(size_t)VOL*(a+NG*c)),o2=(size_t)rep+(size_t)NR*(x+(size_t)V3*t1+(size_t)VOL*(b+NG*c)); zz+=(double)A[o1]*A[o2];} z+=zz;} D[id]+=z*f*f;}
__global__ void mitt(const float*A,int t1,int t2,double f,double*Mi){int V3=NS*NS*NS;int id=blockIdx.x*blockDim.x+threadIdx.x;if(id>=NG*GR*NB)return;int a=id%NG,gr=(id/NG)%GR,ib=id/NG/GR;double z=0;for(int rep=ib+NB*gr;rep<NR;rep+=NB*GR)for(int x=0;x<V3;x++)z+=.5*f*((double)A[(size_t)rep+(size_t)NR*(x+(size_t)V3*t1+(size_t)VOL*a)]+A[(size_t)rep+(size_t)NR*(x+(size_t)V3*t2+(size_t)VOL*a)]);Mi[id]+=z/V3;}
// E[r + Q2*(b + NLEV*(a + NLEV*(i + 3*(gr + GR*ib))))] += Re Sum B_a(x+r,t2) conj B_b(x,t1)   (C und Spiegelung machen den Imaginaerteil im Mittel null)
__global__ void korrw(const float*B,int t1,int t2,double f,double*E){int Q2=NS*NS;size_t id=(size_t)blockIdx.x*blockDim.x+threadIdx.x;size_t n1=(size_t)Q2*NLEV*NLEV*3;if(id>=n1*GR*NB)return;int r=id%Q2,b=(id/Q2)%NLEV,a=(id/Q2/NLEV)%NLEV,i=(id/Q2/NLEV/NLEV)%3;int gr=(id/n1)%GR,ib=id/n1/GR;size_t nq=(size_t)NS*NS*NT*3,d=(size_t)NR*nq*NLEV;
 double z=0;for(int rep=ib+NB*gr;rep<NR;rep+=NB*GR)for(int x=0;x<Q2;x++){int y=(x%NS+r%NS)%NS+NS*((x/NS+r/NS)%NS);size_t o1=(size_t)rep+(size_t)NR*(y+(size_t)Q2*(t2+(size_t)NT*i)+nq*a),o2=(size_t)rep+(size_t)NR*(x+(size_t)Q2*(t1+(size_t)NT*i)+nq*b);z+=(double)B[o1]*B[o2]+(double)B[o1+d]*B[o2+d];}E[id]+=z*f*f;}
int main(int c,char**v){int Ns=atoi(v[1]),Nt=atoi(v[2]),n=atoi(v[3]),nr=atoi(v[4]),nth=atoi(v[5]),nout=atoi(v[6]),nin=atoi(v[7]),nms=atoi(v[8]);float rho=atof(v[9]);unsigned long long sd=atoll(v[10])*0x9E3779B97F4A7C15ULL;FILE*fo=fopen(v[11],"wb");int nb_=c-12;float be[64]={0};for(int i=0;i<nb_;i++)be[i]=atof(v[12+i]);
 nr=nr/(nb_*GR)*(nb_*GR); int V3=Ns*Ns*Ns,vol=V3*Nt; cudaMemcpyToSymbol(NS,&Ns,4);cudaMemcpyToSymbol(NT,&Nt,4);cudaMemcpyToSymbol(NR,&nr,4);cudaMemcpyToSymbol(VOL,&vol,4);cudaMemcpyToSymbol(BETA,be,sizeof be);cudaMemcpyToSymbol(NB,&nb_,4);cudaMemcpyToSymbol(RHO,&rho,4);
 size_t nA=(size_t)nr*vol*NG*2,nB=(size_t)nr*Ns*Ns*Nt*3*NLEV*2,nD=(size_t)V3*NG*NG*2*GR*nb_,nE=(size_t)Ns*Ns*NLEV*NLEV*3*GR*nb_,nM=(size_t)NG*GR*nb_; C*U,*Q;float*A,*B,*A0,*B0;double*D,*D0,*E,*E0,*Mi,*M0;
 if(cudaMalloc(&U,(size_t)nr*4*vol*6*sizeof(C))||cudaMalloc(&Q,(size_t)nr*3*vol*9*sizeof(C))||cudaMalloc(&A,nA*4)||cudaMalloc(&A0,nA*4)||cudaMalloc(&B,nB*4)||cudaMalloc(&B0,nB*4)||cudaMalloc(&D,nD*8)||cudaMalloc(&D0,nD*8)||cudaMalloc(&E,nE*8)||cudaMalloc(&E0,nE*8)||cudaMalloc(&Mi,nM*8)||cudaMalloc(&M0,nM*8)){puts("Speicher");return 1;}
 cudaMemset(D,0,nD*8);cudaMemset(D0,0,nD*8);cudaMemset(E,0,nE*8);cudaMemset(E0,0,nE*8);cudaMemset(Mi,0,nM*8);cudaMemset(M0,0,nM*8);
 // Farben: Paritaet, bei ungeradem Nt zusaetzlich drei Zeitfarben (wie in su3.cu)
 bool ger=(Ns%2==0&&Nt%2==0); if(!ger&&Ns%2){puts("Ns muss gerade sein");return 1;} std::vector<std::vector<int>> F(ger?2:6); for(int s=0;s<vol;s++){int x=s%Ns,y=(s/Ns)%Ns,z=(s/(Ns*Ns))%Ns,t=s/V3; F[ger?(x+y+z+t)&1:((x+y+z)&1)+2*(t==Nt-1?2:t&1)].push_back(s);}
 std::vector<int*> L;for(auto&f:F){int*d;cudaMalloc(&d,f.size()*4);cudaMemcpy(d,f.data(),f.size()*4,cudaMemcpyHostToDevice);L.push_back(d);}
 int T=256;init<<<((size_t)nr*vol+T-1)/T,T>>>(U,1,sd);unsigned sw=0;
 auto sweep=[&](int f1,int f2){for(int mu=0;mu<4;mu++)for(size_t k=0;k<F.size();k++)updf<<<(F[k].size()*(size_t)nr+T-1)/T,T>>>(U,L[k],(int)F[k].size(),mu,sd,sw*8+k,f1,f2);sw++;};
 auto mess=[&](float*a,float*b,int setz){glatt<<<((size_t)nr*vol*3+T-1)/T,T>>>(U,Q);for(int l=0;l<NLEV;l++){plak<<<((size_t)nr*vol*3+T-1)/T,T>>>(U,Q,a,l,setz);poly<<<((size_t)nr*Ns*Ns*Nt*3+T-1)/T,T>>>(U,Q,b,l,setz);}};
 for(int i=0;i<nth;i++)sweep(-1,-1); int off=0; long np=0,n0=0;
 for(int o=0;o<nout;o++){off=(off+(Nt/2+1)/2+(o&1))%Nt;int f1=off,f2=(off+Nt/2)%Nt;cudaMemset(A,0,nA*4);cudaMemset(B,0,nB*4);int nn=0;
  for(int i=0;i<nin;i++){sweep(f1,f2);if(i%nms==nms-1){mess(A,B,0);nn++;}if(i%50==0)cudaDeviceSynchronize();}
  mess(A0,B0,1); double f=1./nn;                               // G(0) aus einer Einzelaufnahme
  for(int t=0;t<Nt;t++){if(t==f1||t==f2)continue;korr<<<(nD+63)/64,64>>>(A0,t,t,1.,D0);korrw<<<(nE+63)/64,64>>>(B0,t,t,1.,E0);mitt<<<(nM+63)/64,64>>>(A0,t,t,1.,M0);n0++;
   int t2=(t+n)%Nt;if(t2==f1||t2==f2)continue;int tr=0,wo=0;for(int k=1;k<n;k++){int y=(t+k)%Nt;if(y==f1||y==f2){tr++;wo=k;}}if(!tr||(n%2==0&&2*wo!=n))continue;
   korr<<<(nD+63)/64,64>>>(A,t,t2,f,D);korrw<<<(nE+63)/64,64>>>(B,t,t2,f,E);mitt<<<(nM+63)/64,64>>>(A,t,t2,f,Mi);np++;}
  cudaDeviceSynchronize(); for(int i=0;i<2;i++)sweep(-1,-1);}
 std::vector<double> h; int kopf[8]={Ns,Nt,n,NLEV,GR,nb_,nr,nin}; fwrite(kopf,4,8,fo);fwrite(be,4,nb_,fo); double z=(double)(nr/(nb_*GR));
 auto aus=[&](double*P,size_t m,double w){h.resize(m);cudaMemcpy(h.data(),P,m*8,cudaMemcpyDeviceToHost);for(auto&x:h)x/=w;fwrite(h.data(),8,m,fo);};
 aus(D0,nD,z*n0);aus(D,nD,z*np);aus(E0,nE,z*n0);aus(E,nE,z*np);aus(M0,nM,z*n0);aus(Mi,nM,z*np);fclose(fo);printf("fertig: %ld Paare je Gitter, %ld Einzelaufnahmen\n",np,n0);return 0;}
