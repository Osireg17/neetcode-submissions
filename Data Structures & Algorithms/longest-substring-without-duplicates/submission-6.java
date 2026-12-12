class Solution {
    public int lengthOfLongestSubstring(String s) {
        /**
        We can't have duplicate in the substring
        p w w k e w

        right pointer = 0, left pointer = 0
        set = ()
        - check if c is in set
            - if not, add c to set, update max length
            - if yes, remove s[left] from set, increment left pointer

        call trace
        set = (p), left pointer = 0, right pointer = 1
        set = (p, w), left pointer = 0, right pointer = 2

        we see w is in set, so we remove s[left] = p from set, increment left pointer to 1
        set = (w), left pointer = 1, right pointer = 2
        we see w is in set, so we remove s[left] = w from set, increment left pointer to 2
        set = (), left pointer = 2, right pointer = 2
        set = (w), left pointer = 2, right pointer = 3
        set = (w, k), left pointer = 2, right pointer = 4
        set = (w, k, e), left pointer = 2, right pointer = 5
        we see w is in set, so we remove s[left] = w from set, increment left pointer to 3
        set = (k, e), left pointer = 3, right pointer = 5
        set = (k, e, w), left pointer = 3, right pointer = 6
        We've reached the end of the string, so we return max length = 3
        *
      */

        int left, right, maxLength;
        left = right = maxLength = 0;
        Set<Character> seen = new HashSet<>();
        while (right < s.length()) {
            char c = s.charAt(right);
            if (!seen.contains(c)) {
                seen.add(c);
                maxLength = Math.max(maxLength, right - left + 1);
                right++;
            } else {
                seen.remove(s.charAt(left));
                left++;
            }
        }
        return maxLength;
    }
}
