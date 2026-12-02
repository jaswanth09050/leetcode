int missingNumber(int* nums, int numsSize) {
    int sum=0;
    int  n=0;
    for (int i=0;i<numsSize; i++){
        
        sum= sum + nums[i];
    }
    int total_sum=(numsSize*(numsSize+1))/2;
    n=total_sum-sum;
    return n;
}