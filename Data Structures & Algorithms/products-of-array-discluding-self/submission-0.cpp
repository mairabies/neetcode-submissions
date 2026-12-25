class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        int n = nums.size();

        vector<int> output(nums.size());
        vector<int> prefix(nums.size());
        vector<int> postfix(nums.size());

        prefix[0] = 1;
        postfix[n - 1] = 1;             // 1 acts as a neutral when both sides dont have a number

        for (int i = 1; i < n; ++i) {             //make sure you are starting after 1
            prefix[i] = nums[i - 1] * prefix[i - 1];
        }

        for (int i = n - 2; i > -1; --i) {              // again, don't inculde the 1 you intialized
            postfix[i] = nums[i + 1] * postfix[i + 1];
        }

        for (int i = 0; i < n; ++i) {
            output[i] = prefix[i] * postfix[i];        // since its offset by the 1's on the ends? we can just use the i'th values
        }

        return output;
    }                            
};
