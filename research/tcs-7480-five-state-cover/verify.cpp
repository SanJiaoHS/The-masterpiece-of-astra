// TCS-7480, order 5: exact nonnegativity certificate for the quintic P.
// Compile: c++ -O3 -std=c++17 verify.cpp -o verify && ./verify
// No input files, floating point, random choices, or nonstandard libraries.
//
// Vertices 0,...,4.  Edges 0,...,9 in lexicographic order.
// A tensor entry is a value of the symmetric five-linear polarization of
// 120*P on generating rays.  Nonnegative entries certify the whole cone.
// A negative mixed entry is not a counterexample: subdivide and retry.

#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {
using I = std::int64_t;
constexpr int N = 2002; // C(10+5-1,5)
constexpr I cutoff = 1000000000000LL;
using Five = std::array<int,5>;
using Order = std::array<int,10>;
using Tensor = std::array<I,N>;
using Edge = std::pair<int,int>;
std::array<Edge,10> edge;
std::array<Five,N> indices;
std::array<int,100000> index_of{};
constexpr int binom[6][6] = {
    {1},{1,1},{1,2,1},{1,3,3,1},{1,4,6,4,1},{1,5,10,10,5,1}
};
struct Replacement {
    int dst, count;
    Five src;
};
std::vector<Replacement> updates[10][10];
I visited=0, leaves=0, roots=0, direct=0, largest=0;
int maxdepth=0;

void check(bool condition) {
    if (!condition) throw std::runtime_error("certificate failed");
}
int code(Five a) {
    std::sort(a.begin(),a.end());
    int z=0;
    for (int v:a) z=10*z+v;
    return z;
}
int pos(Five a) {
    int j=index_of[code(a)];
    check(j>=0 && j<N);
    return j;
}
void initialize() {
    int q=0;
    for(int i=0;i<5;++i) for(int j=i+1;j<5;++j) edge[q++]={i,j};
    check(q==10);
    index_of.fill(-1);
    q=0;
    for(int a=0;a<10;++a) for(int b=a;b<10;++b)
    for(int c=b;c<10;++c) for(int d=c;d<10;++d)
    for(int e=d;e<10;++e) {
        Five w{a,b,c,d,e};
        check(q<N && index_of[code(w)]<0);
        indices[q]=w;
        index_of[code(w)]=q++;
    }
    check(q==N);
    for(int a=0;a<10;++a) for(int b=0;b<10;++b) if(a!=b)
    for(int k=0;k<N;++k) {
        Five w=indices[k];
        Replacement r{k,0,{}};
        // Successively replace 1,...,count copies of a by b.
        for(int &j:w) if(j==a) {
            j=b;
            r.src[r.count++]=pos(w);
        }
        if(r.count) updates[a][b].push_back(r);
    }
}
int incident(int e,int v) { return edge[e].first==v || edge[e].second==v; }
Tensor polynomial() {
    // First compute ordinary monomial coefficients, then polarize.
    Tensor t{};
    int trees=0, forests=0;
    for(int mask=0;mask<1024;++mask) {
        int k=0;
        for(int e=0;e<10;++e) k+=(mask>>e)&1;
        if(k!=3 && k!=4) continue;
        Five label{0,1,2,3,4}, m{};
        bool cycle=false;
        int s=0;
        for(int e=0;e<10;++e) if((mask>>e)&1) {
            m[s++]=e;
            int a=label[edge[e].first], b=label[edge[e].second];
            if(a==b) {cycle=true;break;}
            for(int &j:label) if(j==b) j=a;
        }
        if(cycle) continue;
        if(k==4) {
            ++trees;
            // -4*T*tau, with T=2*sum_e x_e.
            for(int e=0;e<10;++e) {m[4]=e;t[pos(m)]-=8;}
        } else {
            ++forests;
            for(auto [i,j]:edge) if(label[i]!=label[j]) {
                // Ordered factors of (sum_e x_e)^2 - d_i^2 - d_j^2 - 3*d_i*d_j.
                for(int a=0;a<10;++a) for(int b=0;b<10;++b) {
                    m[3]=a; m[4]=b;
                    t[pos(m)]+=1-incident(a,i)*incident(b,i)
                        -incident(a,j)*incident(b,j)-3*incident(a,i)*incident(b,j);
                }
            }
        }
    }
    check(trees==125 && forests==110);
    check(std::accumulate(t.begin(),t.end(),I(0))==0); // P(1,...,1)=0
    for(int k=0;k<N;++k) {
        // Polarized coefficient of 120*P = ordinary coefficient times factorials.
        Order mult{};
        for(int j:indices[k]) t[k]*=++mult[j];
        check(std::abs(t[k])<=cutoff);
        largest=std::max(largest,std::abs(t[k]));
    }
    std::cout<<"trees="<<trees<<" forests="<<forests<<" entries="<<N<<'\n';
    return t;
}
void add_ray(const Tensor &x, Tensor &y, int a, int b) {
    // Replace generator g_a by g_a+g_b. Child is computed from parent, not in place.
    check(&x!=&y && a!=b);
    y=x;
    for(const auto &r:updates[a][b]) {
        I z=x[r.dst];
        for(int j=1;j<=r.count;++j)
            z+=binom[r.count][j]*x[r.src[j-1]];
        // Sum of absolute binomial multipliers <=32; 32*cutoff fits int64.
        check(std::abs(z)<=cutoff);
        largest=std::max(largest,std::abs(z));
        y[r.dst]=z;
    }
}
void certify(const Tensor &x, int depth) {
    check(depth<=24 && visited<2000000);
    ++visited;
    maxdepth=std::max(maxdepth,depth);
    int k=int(std::min_element(x.begin(),x.end())-x.begin());
    if(x[k]>=0) {++leaves;if(depth==0)++direct;return;}
    // Heuristic only. Both subcones are verified whichever pair is chosen.
    int p=-1,q=-1;
    I best=-cutoff-1;
    for(int a:indices[k]) for(int b:indices[k]) if(a<b) {
        Five u=indices[k],v=u;
        *std::find(u.begin(),u.end(),a)=b;
        *std::find(v.begin(),v.end(),b)=a;
        I score=std::min(x[pos(u)],x[pos(v)]);
        if(score>best) { best=score; p=a; q=b; }
    }
    check(p>=0 && p<q && q<10);
    Tensor y;
    add_ray(x,y,p,q);certify(y,depth+1);
    add_ray(x,y,q,p);certify(y,depth+1);
}
std::vector<Order> stabilizer() {
    // Fix the first (heaviest) edge at 01 and take its vertex stabilizer.
    std::vector<Order> result;
    Five r{0,1,2,3,4};
    do {
        Order h{};
        for(int k=0;k<10;++k) {
            auto [i,j]=edge[k];
            Edge b{r[i],r[j]};
            if(b.first>b.second) std::swap(b.first,b.second);
            h[k]=int(std::find(edge.begin(),edge.end(),b)-edge.begin());
            check(h[k]<10);
        }
        if(h[0]==0) result.push_back(h);
    } while(std::next_permutation(r.begin(),r.end()));
    check(result.size()==12);
    return result;
}
bool representative(const Order &p,const std::vector<Order> &H) {
    for(const auto &h:H) for(int k:p) if(h[k]!=k) {
        if(h[k]<k) return false;
        break;
    }
    return true;
}
} // namespace

int main() {
    initialize();
    const Tensor initial=polynomial();
    auto H=stabilizer();
    Order p{0,1,2,3,4,5,6,7,8,9};
    do {
        if(!representative(p,H)) continue;
        ++roots;
        Tensor x=initial, y;
        // Generators become the successive prefix indicator vectors.
        for(int j=1;j<10;++j) {
            add_ray(x,y,p[j],p[j-1]);
            x=y;
        }
        certify(x,0);
    } while(std::next_permutation(p.begin()+1,p.end()));
    check(roots==30240 && 2*leaves==visited+roots);
    std::cout<<"orders="<<roots<<" direct="<<direct<<" nodes="<<visited
             <<" leaves="<<leaves<<" depth="<<maxdepth
             <<" largest_abs_entry="<<largest<<"\n";
    std::cout<<"PASS: P >= 0 on the nonnegative orthant.\n";
}

