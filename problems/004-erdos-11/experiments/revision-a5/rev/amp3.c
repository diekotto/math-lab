#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define NT 11025
static int lists[200][2000]; static int lens[200];
static unsigned char cnt[NT];
static int K, MAXP, LIM9, HI;
static int target[30]; static long nodes=0, sols=0; static int cur[64];
static int nhi=0, nmid=0; static int Nc[32], TN[32];
static int cell[6], P[20], Q[21], CP[6][20], CQ[6][21];
static void add(int a){int*l=lists[a];for(int i=0;i<lens[a];i++){int t=l[i];int c=++cnt[t]; Nc[c]++; if(c==HI){nhi++;nmid--;} else if(c==HI-1) nmid++;}
  int c=a%6,p=a%20,q=a%21; cell[c]++;P[p]++;Q[q]++;CP[c][p]++;CQ[c][q]++;}
static void rem(int a){int*l=lists[a];for(int i=0;i<lens[a];i++){int t=l[i];int c=cnt[t]--; Nc[c]--; if(c==HI){nhi--;nmid++;} else if(c==HI-1) nmid--;}
  int c=a%6,p=a%20,q=a%21; cell[c]--;P[p]--;Q[q]--;CP[c][p]--;CQ[c][q]--;}
static int unions_ok(int a){
  int c=a%6,p=a%20,q=a%21;
  if(cell[c]>6) return 0;
  for(int x=0;x<20;x++) if(cell[c]+P[x]-CP[c][x]>7) return 0;
  for(int x=0;x<21;x++) if(cell[c]+Q[x]-CQ[c][x]>7) return 0;
  for(int x=0;x<6;x++){ if(cell[x]+P[p]-CP[x][p]>7) return 0; if(cell[x]+Q[q]-CQ[x][q]>7) return 0;}
  return 1;}
static void dfs(int pos,int ch){
  nodes++;
  if(ch==K){int h[30]={0};for(int t=0;t<NT;t++)h[cnt[t]]++; for(int j=0;j<30;j++) if(h[j]!=target[j]) return;
    sols++; printf("SOL:");for(int i=0;i<K;i++)printf(" %d",cur[i]);printf("\n");fflush(stdout);return;}
  if(pos>MAXP) return;
  if(ch+(MAXP-pos+1)<K) return;
  add(pos);
  int okN=1; for(int j=1;j<30;j++) if(Nc[j]>TN[j]) okN=0; if(okN && nhi==0 && nmid<=LIM9 && unions_ok(pos)){cur[ch]=pos;dfs(pos+1,ch+1);}
  rem(pos);
  dfs(pos+1,ch);
}
int main(int argc,char**argv){
  K=atoi(argv[1]); MAXP=atoi(argv[2]); HI=atoi(argv[3]); LIM9=atoi(argv[4]);
  for(int j=5;j<argc;j++) target[j-5]=atoi(argv[j]);
  for(int a=0;a<=MAXP;a++){ int r9=1,r25=1,r49=1; for(int e=0;e<a;e++){r9=r9*2%9;r25=r25*2%25;r49=r49*2%49;}
    lens[a]=0; for(int x=0;x<9;x++)for(int y=0;y<25;y++)for(int z=0;z<49;z++) if(x==r9||y==r25||z==r49) lists[a][lens[a]++]=(x*25+y)*49+z; }
  for(int j=29;j>=0;j--) TN[j]=target[j]+(j<29?TN[j+1]:0);
  add(0); cur[0]=0; dfs(1,1);
  fprintf(stderr,"nodes=%ld sols=%ld\n",nodes,sols);
}
