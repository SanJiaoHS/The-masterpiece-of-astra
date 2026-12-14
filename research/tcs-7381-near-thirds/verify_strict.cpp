// Deterministic integer checker for the lower-bound certificate. No linear solver,
// random sampling, floating point, or nonstandard libraries. Use GCC/Clang with
// signed __int128.  See the paper for notation, integer bounds, and proof.
// g++ -std=c++17 -O2 verify_strict.cpp -o verify_strict && ./verify_strict strict-full.txt
#include <algorithm>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using I = __int128_t;
using namespace std;
constexpr int K=768;
constexpr I S=1000000000000LL;     // scale for the potential
constexpr I P=1, Z=0, D=3*K;  // numerator of p_j, p_0 and common denominator
constexpr I A=2*S/5;
constexpr I goal=116513, unit=100000;
constexpr I L=(S*goal*(2*D+Z)+6*unit*D-1)/(6*unit*D); // round rate UP
static_assert(Z+3*K*P==D && Z%2==0 && K<=1024 && D<=400000);
static_assert(L>0 && L<S);

[[noreturn]] void fail(const char* why) {cerr<<"FAIL: "<<why<<'\n';exit(1);}
I floordiv(I x,I y) {
    if(y<=0)fail("denominator");
    I r=x/y-(x%y<0);
    if(r< -2*S || r>2*S)fail("potential out of range");
    return r;
}
string show(I x) {
    if (x<0) return "-"+show(-x);
    if (x<10) return string(1,char('0'+x));
    return show(x/10)+char('0'+x%10);
}
struct Row {
    I a=0;
    vector<I> b,c,f,R;
    Row():b(K+1),c(K+1),f(K+1),R(K+1){}
};
int main(int argc,char **argv) {
    if(argc!=2)fail("usage: ./verify_strict strict-full.txt");
    ifstream input(argv[1]);
    // Certificate order {1},...,{K}; then {x,h} in increasing h, then x.
    // a[x][h] stores {x,h} if x>0 and {h} if x=0. a[0][0]=0.
    vector<vector<I>> a(K+1,vector<I>(K+1));
    auto read=[&](int x,int h){
        long long v;
        if(!(input>>v) || v< -2*S || v>2*S)fail("invalid witness entry");
        a[x][h]=v;
    };
    for(int h=1;h<=K;h++)read(0,h);
    for(int h=2;h<=K;h++)for(int x=1;x<h;x++)read(x,h);
    input>>ws; if(!input.eof() || input.bad())fail("trailing data");
    vector<Row> small(K+1);
    Row scratch;
    I minSlack=100*S*D, maxGrad=-100*S*D;
    long long masks=0, direct=0, implicit=0;
    auto gradient=[&](I d) {
        if(d>D*A) fail("gradient bound");
        maxGrad=max(maxGrad,d);
    };
    auto check=[&](int x,int h){
        masks++;
        Row &g=x?scratch:small[h];
        // For the empty set both coefficients below vanish.
        const Row &first=small[x?h:0], &second=small[x];
        I H=2*P*h;
        I u=x?2*P*x:H, v=H-u;
        g.a=a[x][h];
        auto after=[&](int j){return a[h][j]-(x?A:0);};
        if(h)gradient(D*(first.a-g.a));
        direct++;
        // A single Z (j=0) or V_j. These are always possible.
        for(int j=0;j<=K;j++){
            I n=(D-H)*g.a-D*L+u*first.b[j]+v*second.b[j];
            if(j>h)n+=2*P*(j-h)*(after(j)-g.a);
            g.b[j]=floordiv(n,D);
            if(h)gradient(D*(first.b[j]-g.b[j]));
            direct++;
        }
        // Two U-items, with maximum level t.  R[t]/D stores the LOWER
        // surrogate f_t + Q*_t. Actual q-potentials are defined analytically.
        I pref=Z*g.b[0];
        for(int t=1;t<=K;t++){
            if(t>h){
                I C=Z+P*(t-1), E=D-H-C;
                I n=D*C*S-D*(D+C)*L+E*(D*g.a+pref)+u*first.R[t]+v*second.R[t];
                g.f[t]=floordiv(n,D*D-C*C);
                g.R[t]=2*D*g.f[t]+D*L-C*S-E*g.a-u*first.f[t]-v*second.f[t];
                if(h)gradient(D*(first.f[t]-g.f[t]));
                else for(int j=0;j<t;j++)gradient(D*L+C*(g.b[j]-g.f[t]));
                direct++; implicit+=t;
            }
            pref+=P*g.b[t];
        }
        // A single U_i. Suffix sums include all insertions at j>=i and
        // all higher-level U_l arrivals, respectively.
        I ins=0,hi=0,weightedC=0;
        for(int i=K;i>h;i--){
            ins+=P*after(i);
            I n=-D*L+(Z+P*(i-1))*g.a+2*P*(i-h)*g.f[i]+hi+ins+u*first.c[i]+v*second.c[i];
            g.c[i]=floordiv(n,D);
            hi+=2*P*g.f[i]; weightedC+=2*P*g.c[i];
            if(h)gradient(D*(first.c[i]-g.c[i]));
            direct++;
        }
        // No single item and no pair of U's: only these a_B are supplied.
        I slack=(D-H)*S-D*L+pref+weightedC+u*first.a+v*second.a-D*g.a;
        if(slack<0)fail("negative Bellman slack at a supplied state");
        minSlack=min(minSlack,slack);
    };
    check(0,0);
    for(int h=1;h<=K;h++)check(0,h);
    for(int h=2;h<=K;h++)for(int x=1;x<h;x++)check(x,h);
    cout<<"PASS K="<<K<<", target="<<show(goal)<<"/"<<show(unit)<<"\n"
        <<"lambda="<<show(L)<<"/"<<show(S)<<", masks="<<masks
        <<", directly computed states="<<direct<<", implicit states="<<implicit<<"\n"
        <<"minimum a-state slack="<<show(minSlack)<<"/"<<show(D*S)<<"\n"
        <<"largest tested gradient="<<show(maxGrad)<<"/"<<show(D*S)
        <<" <= "<<show(D*A)<<"/"<<show(D*S)<<"\n";
}
