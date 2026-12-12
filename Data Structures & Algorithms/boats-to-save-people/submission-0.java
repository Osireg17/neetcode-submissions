class Solution {
    public int numRescueBoats(int[] people, int limit) {
        /**
        2 people per boat up to limit
        need to find the minimum number of boats to carry everyone

        people = [1, 2, 2, 3, 3]
                  L           R

        limit = 3

        [1, 2, 4, 5]
         L        R

        We need to sort it first
        We make the check of L + R <= limit
        If not then we check if R <= limit
        *
      */
        Arrays.sort(people);
        int left = 0;
        int right = people.length - 1;
        int boats = 0;
        while (left <= right) {
            if (people[left] + people[right] <= limit) {
                left++;
            }
            if (people[right] <= limit){
                right --;
            }
            boats++;
        }
        return boats;
    }
}