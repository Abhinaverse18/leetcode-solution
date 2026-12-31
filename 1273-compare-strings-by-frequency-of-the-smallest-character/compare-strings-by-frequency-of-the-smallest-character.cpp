class Solution {
public:
    vector<int> numSmallerByFrequency(vector<string>& queries, vector<string>& words) {
        int cnt[12] = {0};
        for (const string& w : words) cnt[f(w)]++;
        for (int i = 10; i >= 0; i--) cnt[i] += cnt[i + 1];

        vector<int> ans;
        for (const string& q : queries) ans.push_back(cnt[f(q) + 1]);

        return ans;
    }

private:
    int f(const string& s) {
        char mn = *min_element(s.begin(), s.end());
        return count(s.begin(), s.end(), mn);
    }
};