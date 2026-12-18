class Solution {
public:
    int rob(vector<int>& nums) {
        int prev = 0;
        int curr = 0;

        for (int num : nums) {
            int next = max(curr, prev + num);
            prev = curr;
            curr = next;
        }

        return curr;
    }
};