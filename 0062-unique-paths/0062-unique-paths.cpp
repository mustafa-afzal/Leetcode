class Solution {
public:
    int uniquePaths(int m, int n) {
        vector<vector<int>> memo(m, vector<int>(n, 1));
        for (int r = 1; r < m; ++r) {
            for (int c = 1; c < n; ++c) {
                memo[r][c] = memo[r-1][c] + memo[r][c-1];
            }
        }
        return memo[m - 1][n - 1];
    }
};