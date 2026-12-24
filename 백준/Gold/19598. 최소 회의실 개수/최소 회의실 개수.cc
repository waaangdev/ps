#define _USE_MATH_DEFINES
#include <bits/stdc++.h>

using namespace std;

typedef long long int ll;
typedef unsigned long long int ull;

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

// struct int_pair {
// 	int first;
// 	int second;
// };

//bool compare(int_pair i, int_pair j) {
//	if (i.first == j.first) {
//		return i.second < j.second;
//	}
//	return i.first < j.first;
//}

//auto [a,b,c] = tuple(1,2,3);



ll n;
vector<tuple<int,int,int>> li;
vector<int> rl[50505];
priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>> pq;

int sol() {
	cin >> n;
	for(int i = 0 ; i < n;i++){
		int s,e;
		cin >>s>>e;
		li.push_back({s,e,i});
	}
	ll rr=1;
	sort(li.begin(),li.end());
	pq.push({0,0});
	for(int i = 0 ; i < n;i++){
		if(pq.top().first > get<0>(li[i])){
			pq.push({get<1>(li[i]),rr});
			rl[rr].push_back(get<2>(li[i]));
			rr+=1;
			continue;
		}
		rl[pq.top().second].push_back(get<2>(li[i]));
		pq.push({get<1>(li[i]),pq.top().second});
		pq.pop();
	}
	cout << rr<<"\n";
	return 0;
}

int main() {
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