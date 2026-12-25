class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        if (nums.size() < 2) {
            return false;
        }

        sort(nums.begin(), nums.end());
        
        for (unsigned int i = 1; i < nums.size(); ++i) {
            if (nums[i] == nums[i - 1]) {
                return true;
            }
        }

        return false;
    }
};
