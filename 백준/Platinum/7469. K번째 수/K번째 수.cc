#define _USE_MATH_DEFINES
#include <bits/stdc++.h>

#define forf(i,a,b) for(int i =a; i<=b; i++)
#define forb(i,a,b) for(int i =a; i>=b; i--)
#define all(v) v.begin(), v.end()

using namespace std;

int _case = 1;
int _caseidx = 0;

template <typename... Args>
void print(Args... pack) {
    ((cout << pack << " "), ...);
}
template<typename T> using MinHeap = priority_queue<T, vector<T>, greater<T>>;
template <typename T> bool minimize(T &target, T candidate) {
    return target > candidate ? (target = candidate, true) : false;
}
template <typename T> bool maximize(T &target, T candidate) {
    return target < candidate ? (target = candidate, true) : false;
}

//auto [a,b,c] = tuple(1,2,3);


#define MOS 320

int n,m;
int li_raw[101010];
int li[101010];
int li2[101010];
int mos[320][101010];
map<int,int> maps;
int maps2[101010];

int sol() {
    cin >> n>>m;
    for(int i = 0;i<n;i++){
        cin >> li_raw[i];
        maps2[i]=li_raw[i];
    }
    sort(maps2,maps2+n);

    for(int i = 0;i<n;i++){
        maps[maps2[i]]=i;
    }
    for(int i = 0;i<n;i++){
        li[i]=maps[li_raw[i]];
        //cout<<maps2[i];
        li2[i] = li[i];
    }

    for(int i = 0;i<n/MOS;i++){
        sort(li2+(i*MOS),li2+(i*MOS+MOS));
        for(int j = 0;j<MOS;j++){
            mos[i][li2[i*MOS+j]] = 1;
        }
        for(int j = 1;j<101010;j++){
            mos[i][j] += mos[i][j-1];
        }
    }

    for(int k = 0;k<m;k++){
        int l,r,c;
        cin >>l>>r>>c;
        l-=1;

        int ll,rr;
        ll = -1;
        rr = 101010;
        while (ll+1!=rr){
            int mid = (ll+rr)/2;

            int d = 0;

            int d2 = 0;
            for(int i = ((l+(MOS-1))/MOS);i<((r-1)/MOS);i++){
                d+=mos[i][mid];
                d2=1;
            }
            if(d2 ==1){
                for (int i = l;i<((l+(MOS-1))/MOS)*MOS;i++){
                    if(li[i]<=mid) d++;
                }
                for (int i = ((r-1)/MOS)*MOS;i<r;i++){
                    if(li[i]<=mid) d++;
                }
            }
            else{
                for (int i = l;i<r;i++){
                    if(li[i]<=mid) d++;
                }
            }
            //cout << mid<<" "<<d<<" "<< c<<"\n";

            if(d < c){
                ll=mid;
            }
            else{
                rr=mid;
            }
        }
        cout << maps2[rr]<<"\n";


        

    }


	
	return 0;
}

signed main() {
	ios_base::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	//cin >> _case;
	for (_caseidx = 0; _caseidx < _case; _caseidx++) {
		if (sol()) break;
	}
	//while (!sol()) {
	//}
}






