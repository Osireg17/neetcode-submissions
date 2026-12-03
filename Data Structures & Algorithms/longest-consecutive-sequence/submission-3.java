class Solution {
    public int longestConsecutive(int[] nums) {
       /*
       
       - arrays can contain duplicates
       - array isn't sorted and we can't sort it would take too long
       */ 
        Arrays.sort(nums);
        if (nums.length == 0){
            return 0;
        }
        int longest = 1;
        int current = 1;
        for(int i = 1; i < nums.length; i++) {
            if (nums[i] == nums[i - 1] + 1) {
                current++;
            } else if (nums[i] != nums[i - 1]) {
                current = 1;
            }
            longest = Math.max(longest, current);
        }
        return longest;
    }
}