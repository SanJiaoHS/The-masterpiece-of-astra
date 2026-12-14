// Optional floating-point search. Not part of the proof.
// Compile: g++ -O3 -std=c++17 -shared -fPIC search.cpp -o search.so
#include <vector>
#include <algorithm>
#include <cmath>
#include <cstdio>
using namespace std;
struct Row{
    vector<double> b,c,f,s;
    explicit Row(int n): b(n+1), c(n+1), f(n+1), s(n+1){}
};
extern "C" double apply(int k,double z,double A,const double *x,double *out,int checks){
    // x[0] is lambda; other components are the nonempty a_B.
    auto index=[k](int i,int j){return i?k+(j-2)*(j-1)/2+i:j;};
    double p=(1-z)/(3*k),lambda=x[0],grad=-5;
    vector<Row> mem(k+2,Row(k));
    auto step=[&](int i,int j){
        int r=index(i,j);
        auto &g=mem[i?k+1:j]; auto &lo=mem[i?j:0]; auto &hi=mem[i];
        double u=2*p*(i?i:j),v=i?2*p*(j-i):0, H=2*p*j;
        double a=r?x[r]:0,al=i?x[j]:0,ah=i?x[i]:0, B=0,sa=0;
        for(int l=0;l<=k;l++){
            if(l>j){
                double C=z+p*(l-1),D=1-H-C,mix=u*lo.s[l]+v*hi.s[l];
                double f=(C-lambda*(1+C)+D*(a+B)+mix)/(1-C*C);
                g.f[l]=f; g.s[l]=2*f+lambda-C-D*a-u*lo.f[l]-v*hi.f[l];
            }
            double val=(1-H)*a-lambda+u*lo.b[l]+v*hi.b[l];
            if(l>j) val+=2*p*(l-j)*(x[index(j,l)]-(i?A:0)-a);
            g.b[l]=val; B+=(l?p:z)*val;
        }
        double uf=0,vp=0;
        for(int l=k;l>j;l--){
            vp+=p*(x[index(j,l)]-(i?A:0));
            double val=-lambda+(z+p*(l-1))*a+2*p*(l-j)*g.f[l]+uf+vp+u*lo.c[l]+v*hi.c[l];
            uf+=2*p*g.f[l];sa+=2*p*val;g.c[l]=val;
        }
        out[r]=1-H-lambda+B+sa+u*al+v*ah-a;
        if(checks){
            if(j){
                grad=max(grad,al-a);
                for(int l=0;l<=k;l++)grad=max(grad,lo.b[l]-g.b[l]);
                for(int l=j+1;l<=k;l++){grad=max(grad,lo.c[l]-g.c[l]);grad=max(grad,lo.f[l]-g.f[l]);}
            }else{
                for(int t=1;t<=k;t++)for(int l=0;l<t;l++)grad=max(grad,lambda+(z+p*(t-1))*(g.b[l]-g.f[t]));
            }
        }
    };
    step(0,0); for(int j=1;j<=k;j++)step(0,j);
    for(int j=2;j<=k;j++)for(int i=1;i<j;i++)step(i,j);
    return grad;
}
