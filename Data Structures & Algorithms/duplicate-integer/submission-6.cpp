class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        return unordered_set<int>(nums.begin(), nums.end()).size() < nums.size();
    }
};

// This works becuase a hashset only allows unique values. So if there are less unique values than total values
// there HAS to be a duplicate