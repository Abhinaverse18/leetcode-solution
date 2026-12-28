class Solution {
public:
    int findPairs(vector<int>& nums, int k) {
        unordered_map<int, int> freq;
        for (int x : nums) freq[x]++;

        int count = 0;
        for (auto& [x, c] : freq) {
            if (k == 0) {
                if (c > 1) count++;
            } else {
                if (freq.count(x + k)) count++;
            }
        }

        return count;
    }
};