#include <math.h>
#include <stdlib.h>
// P: nt*3*3 cam coords (x px, y px, z depth) already projected; w: 1/z for persp (or 1)
void rast(int nt,const float*P,const float*UV,const unsigned char*tex,int tw,int th,int W,int H,unsigned char*out,float*zb,int persp,const float*shade){
 for(int t=0;t<nt;t++){const float*p=P+9*t;const float*u=UV+6*t;
  float x0=p[0],y0=p[1],x1=p[3],y1=p[4],x2=p[6],y2=p[7];
  float d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0); if(fabsf(d)<1e-9)continue;
  int a=fmaxf(0,floorf(fminf(x0,fminf(x1,x2)))),b=fminf(W-1,ceilf(fmaxf(x0,fmaxf(x1,x2))));
  int c=fmaxf(0,floorf(fminf(y0,fminf(y1,y2)))),e=fminf(H-1,ceilf(fmaxf(y0,fmaxf(y1,y2))));
  for(int y=c;y<=e;y++)for(int x=a;x<=b;x++){
   float l1=((x-x0)*(y2-y0)-(x2-x0)*(y-y0))/d,l2=((x1-x0)*(y-y0)-(x-x0)*(y1-y0))/d,l0=1-l1-l2;
   if(l0<-1e-4||l1<-1e-4||l2<-1e-4)continue;
   float z;float w0=l0,w1=l1,w2=l2;
   if(persp){w0/=p[2];w1/=p[5];w2/=p[8];float s=w0+w1+w2;z=1/s;w0*=z;w1*=z;w2*=z;}else z=l0*p[2]+l1*p[5]+l2*p[8];
   if(z>=zb[y*W+x])continue; zb[y*W+x]=z;
   float U=w0*u[0]+w1*u[2]+w2*u[4],V=w0*u[1]+w1*u[3]+w2*u[5];
   int tx=U*tw,ty=(1-V)*th;tx=tx<0?0:tx>=tw?tw-1:tx;ty=ty<0?0:ty>=th?th-1:ty;
   for(int k=0;k<3;k++)out[3*(y*W+x)+k]=tex[3*(ty*tw+tx)+k]*shade[t];
  }}}
