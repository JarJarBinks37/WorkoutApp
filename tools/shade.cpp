// Orthographic ellipsoid rasterizer for the offline trainer renders.
#include <cmath>
#include <algorithm>
#include <vector>
using namespace std;
extern "C" void shade(int n,int count,const float *p,unsigned char *rgba){
 vector<float> depth(n*n,-1e5);
 vector<float> weights(n*n);
 for(;count--;p+=16){
  float X=p[0],Y=p[1],Z=p[2],a=p[3],b=p[4],c=p[5],d=p[6],e=p[7],f=p[8];
  for(int y=max(0,int(Y-p[10])); y<=min(n-1,int(Y+p[10]));y++){
   float v=y-Y;
   for(int x=max(0,int(X-p[9]));x<=min(n-1,int(X+p[9]));x++){
    float u=x-X,h=c*u+e*v,q=h*h-f*(a*u*u+2*b*u*v+d*v*v-1);
    if(q<=0) continue;
    float w=(sqrtf(q)-h)/f;
    int i=y*n+x;
    // Blend adjacent sections of the same shirt with a soft depth test.
    float delta=Z+w-depth[i], mix=1;
    if(p[14]==11 && weights[i]>0){
      if(delta < -12)continue;
      float old=weights[i]*expf(-max(0.f,delta)*.42f);
      float add=expf(min(0.f,delta)*.42f);
      weights[i]=old+add;
      mix=add/weights[i];
    }else{
      if(delta<0)continue;
      weights[i]=(p[14]==11);
    }
    depth[i]=max(depth[i],Z+w);
    float nx=a*u+b*v+c*w,ny=b*u+d*v+e*w,nz=h+f*w;
    float inv=1/sqrtf(nx*nx+ny*ny+nz*nz);
    nx*=inv;ny*=inv;nz*=inv;
    float l=max(0.f,-.46f*nx-.59f*ny+.66f*nz);
    float spec=max(0.f,-.25f*nx-.32f*ny+.914f*nz);
    spec*=spec;spec*=spec;spec*=spec;spec*=spec;
    float rim=powf(1-nz,3)*max(0.f,nx-ny*.5f);
    for(int k=0;k<3;k++)rgba[i*4+k]=(1-mix)*rgba[i*4+k]+mix*clamp(p[11+k]*(.54f+.53f*l)+p[14]*spec+rim*(34+k*14),0.f,255.f);
    rgba[i*4+3]=255;
   }
  }
 }
 // Screen-space contact shading across overlapping surfaces.
 for(int y=18;y<n-18;y++)for(int x=18;x<n-18;x++){
  int i=y*n+x;
  if(!rgba[4*i+3])continue;
  float occ=0;
  for(int j:{3,8,16})for(int off:{1,-1,n,-n,n+1,n-1,-n+1,-n-1}){
   float z=depth[i+j*off]-depth[i];
   if(z>j*.9f && z<120)occ+=min(1.f,(z-j*.9f)/12);
  }
  for(int k=0;k<3;k++)rgba[i*4+k]*=1-.028f*occ;
 }
}
