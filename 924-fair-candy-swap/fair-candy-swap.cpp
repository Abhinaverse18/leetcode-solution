class Solution {
public:
    vector<int> fairCandySwap(vector<int>& aliceSizes, vector<int>& bobSizes) {
        int sumA = accumulate(aliceSizes.begin(), aliceSizes.end(), 0);
        int sumB = accumulate(bobSizes.begin(), bobSizes.end(), 0);
        int delta = (sumB - sumA) / 2;

        unordered_set<int> bob(bobSizes.begin(), bobSizes.end());

        for (int x : aliceSizes) {
            if (bob.count(x + delta)) return {x, x + delta};
        }

        return {};
    }
};