class Solution {
public:
    int hammingWeight(uint32_t n) {
        int count = 1;
        if (n == 0) {
            return 0;
        }
        while (n & (n-1)){
            count++;
            n &= (n-1);
        }
        return count;
    }
};
