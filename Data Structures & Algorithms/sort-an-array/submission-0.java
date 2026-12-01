class Solution {
    public int[] sortArray(int[] nums) {
        PriorityQueue<Integer> minHeap = new PriorityQueue<>();
        for (int num : nums) {
            minHeap.offer(num);
        }
        for (int i = 0; i < nums.length; i++){
            int num = minHeap.poll();
            nums[i] = num;
        }

        return nums;

    }
}