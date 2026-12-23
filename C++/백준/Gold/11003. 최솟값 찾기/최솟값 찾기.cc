#include <iostream>
#include <vector>
#include <deque>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);
    
    int n, l;

    cin >> n >> l;
    int x;
    deque<pair<int, int>> dq;
    for (int i = 0; i < n; i++) {
        cin >> x;

        while (!dq.empty() && dq.back().second > x) {
            dq.pop_back();
        }

        dq.push_back({i, x});
        if (dq.front().first < i - l + 1) {
            dq.pop_front();
        }

        cout << dq.front().second << " ";
    }
}
