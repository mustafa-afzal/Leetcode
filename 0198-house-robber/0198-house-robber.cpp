#include <algorithm>

class Solution {
public:
    int rob(vector<int>& nums) {
        vector<int> memo(nums.size() + 1, 0);
        memo[0] = 0;
        memo[1] = nums[0];
        for (int i = 2; i <= nums.size(); ++i) {
            // Skip or Take Curr
            memo[i] = max(memo[i - 1], memo[i - 2] + nums[i - 1]);
        }
        return memo[nums.size()];
    }
};

