class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> seen;
        for (int vals : nums) {
            if (seen.count(vals)) { //see if its seen (is it in hashset)
                return true;
            }
            seen.insert(vals); //if not seen (is new number) then add to hashset
        }
        return false;
    }
};
