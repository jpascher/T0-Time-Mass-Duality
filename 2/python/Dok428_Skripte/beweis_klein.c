// Dok. 428, Satz 3, Gegenprobe zu Schritt 11: direktes Aufzaehlen aller Kantenmengen ohne lose Enden mit hoechstens NM Kanten auf dem Torus 4x4x4 (= Wuerfelgraph Q6: 64 Plaetze, 192 Kanten),
// die eine feste Kante enthalten; Gesamtzahl = 192/n mal so viele (Q6 ist kantentransitiv). Ausgabe: n n3 n4 n5 n6 Anzahl(gesamt), dazu nur zusammenhaengende.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int NM, E[192][2], inc[64][6], deg[64]; static signed char st[192]; static long long cnt[24][9][9][9][9],con[24][9][9][9][9]; static int lst[64];
static int zus(int n){ int p[64]; for(int i=0;i<64;i++)p[i]=i; int comp=0; for(int i=0;i<64;i++)if(deg[i])comp++; for(int k=0;k<n;k++){int a=E[lst[k]][0],b=E[lst[k]][1]; while(p[a]!=a)a=p[a]; while(p[b]!=b)b=p[b]; if(a!=b){p[a]=b;comp--;}} return comp==1; }
static void f(int n,int leaves){
  if(2*(NM-n)<leaves) return;            // jede neue Kante beseitigt hoechstens zwei lose Enden
  if(leaves){ int v=-1; for(int k=0;k<n&&v<0;k++){ if(deg[E[lst[k]][0]]==1)v=E[lst[k]][0]; else if(deg[E[lst[k]][1]]==1)v=E[lst[k]][1]; }
    if(n==NM) return;
    // Mindestabstand: v muss einen anderen Platz des Graphen erreichen
    int dmin=9; for(int k=0;k<n;k++)for(int s=0;s<2;s++){int x=E[lst[k]][s]; if(x!=v){int d=__builtin_popcount(x^v); if(d==1){ int fr=0; for(int j=0;j<6;j++){int e=inc[v][j]; if((E[e][0]^E[e][1]^v)==x&&st[e]==0)fr=1;} if(!fr)d=3; } if(d<dmin)dmin=d;}}
    if(dmin>NM-n) return;
    int aus[6],na=0; for(int j=0;j<6;j++){ int e=inc[v][j]; if(st[e])continue; int x=E[e][0]^E[e][1]^v; st[e]=1; lst[n]=e; int l=leaves-1+(deg[x]==0)-(deg[x]==1); deg[v]++;deg[x]++; f(n+1,l); deg[v]--;deg[x]--; st[e]=-1; aus[na++]=e; }
    for(int j=0;j<na;j++)st[aus[j]]=0; return; }
  int d[7]={0}; for(int i=0;i<64;i++)d[deg[i]]++; cnt[n][d[3]][d[4]][d[5]][d[6]]++; if(zus(n))con[n][d[3]][d[4]][d[5]][d[6]]++;
  if(n==NM) return; static int stapel[24][192]; int na=0; int *aus=stapel[n];
  for(int e=0;e<192;e++){ if(st[e])continue; int a=E[e][0],b=E[e][1]; int l=(deg[a]==0)+(deg[b]==0); st[e]=1; lst[n]=e; deg[a]++;deg[b]++; f(n+1,l); deg[a]--;deg[b]--; st[e]=-1; aus[na++]=e; }
  for(int j=0;j<na;j++)st[aus[j]]=0; }
int main(int c,char**v){ NM=atoi(v[1]); int k=0; for(int a=0;a<64;a++)for(int b=0;b<6;b++)if(!(a>>b&1)){E[k][0]=a;E[k][1]=a|1<<b;k++;} int q[64]={0}; for(int e=0;e<192;e++)for(int s=0;s<2;s++)inc[E[e][s]][q[E[e][s]]++]=e;
  st[0]=1; lst[0]=0; deg[E[0][0]]=deg[E[0][1]]=1; f(1,2);
  for(int n=1;n<=NM;n++)for(int a=0;a<9;a++)for(int b=0;b<9;b++)for(int d=0;d<9;d++)for(int g=0;g<9;g++)if(cnt[n][a][b][d][g]) printf("%d %d %d %d %d %lld %lld\n",n,a,b,d,g,cnt[n][a][b][d][g]*192/n,con[n][a][b][d][g]*192/n);
  return 0; }
