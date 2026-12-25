class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        // sort it
        // identify 
        unordered_set<int> hashNums(begin(nums), end(nums));
        int longest = 0;

        for (int i = 0; i < nums.size(); ++i) {
            if (hashNums.find(nums[i] - 1) == hashNums.end()) {     // to find starting num (no num bfr it)
                int ctr = 1;
                while (hashNums.find(nums[i] + ctr) != hashNums.end()) {        // add counter bcs every time it works ctr = +1 +1 +1 +1... and you dont have to modify i ☻
                    ++ctr;
                }

                longest = max(ctr, longest);
            }
        }
        return longest;
    }
};
