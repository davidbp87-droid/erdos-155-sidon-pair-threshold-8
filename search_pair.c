#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static unsigned long long rs;static unsigned rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs>>32;}
static int energy(int*B,int*C){int cnt[256]={0};int e=0;
for(int s=0;s<2;s++){int*A=s?C:B;for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){int d=abs(A[i]-A[j]);if(d==0)e+=50;else cnt[d]++;}}
for(int d=1;d<256;d++)if(cnt[d]>1)e+=(cnt[d]-1)*10;
int mx=0;for(int i=0;i<8;i++){if(B[i]>mx)mx=B[i];if(C[i]>mx)mx=C[i];}
return e*100+mx;}
static int cmp(const void*x,const void*y){return *(int*)x-*(int*)y;}
int main(int argc,char**argv){rs=atol(argv[1]);int best=9999;
for(int restart=0;restart<5000;restart++){int B[8],C[8];B[0]=C[0]=1;
for(int i=1;i<8;i++){B[i]=1+rnd()%80;C[i]=1+rnd()%80;}
int cur=energy(B,C);double T=200;
for(int it=0;it<40000;it++){T*=0.9999;int which=rnd()%2;int i=1+rnd()%7;int*A=which?C:B;int old=A[i];
int nv=old+(int)(rnd()%21)-10;if(rnd()%4==0)nv=1+rnd()%85;if(nv<1||nv>120)continue;
A[i]=nv;int s=energy(B,C);
if(s<=cur||(rnd()%1000000)/1e6<exp((cur-s)/T))cur=s;else A[i]=old;}
int e=energy(B,C);int mx=e%100;int coll=e/100;
if(coll==0&&mx<best){best=mx;qsort(B,8,4,cmp);qsort(C,8,4,cmp);
printf("restart %d k=%d B:",restart,best);for(int i=0;i<8;i++)printf(" %d",B[i]);printf(" C:");for(int i=0;i<8;i++)printf(" %d",C[i]);printf("\n");fflush(stdout);}
}
printf("best k %d\n",best);}
