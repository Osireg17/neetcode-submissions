class Solution {
    public int maxArea(int[] heights) {
       /** 
        left, right = 0, len of the heights
        res = 0
        while left < right:
            distance = right - left
            area = max(res, distance x min(value at left, value at right))
            if left < right:
                move left
            else
                move right

        return res 
        **/
        int left = 0;
        int right = heights.length -1;
        int result = 0;

        while (left < right){
            int distance = right - left;
            int area = distance * Math.min(heights[left], heights[right]);
            result = Math.max(result, area);
            if (heights[left] < heights[right]){
                left++;
            } else{
                right--;
            }
        }
        
        return result;
    }
}
