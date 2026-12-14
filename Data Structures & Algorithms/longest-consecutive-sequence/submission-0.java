class Solution {
    public int longestConsecutive(int[] nums) {
        /*
            HashMap storing the length of each sequence 
            And since we need the boundary add both sides right(num +1) and left (num -1)

            Update the boundary of the sequence with the value of the new length adding num
            Then update res
        
        */
        HashMap<Integer, Integer> map = new HashMap<>();
        int res = 0;

        for(int num: nums){
            if(!map.containsKey(num)){
                map.put(num, map.getOrDefault(num - 1, 0) + map.getOrDefault(num + 1, 0) + 1);
                map.put(num - map.getOrDefault(num - 1, 0), map.get(num));
                map.put(num + map.getOrDefault(num + 1, 0), map.get(num));
                res = Math.max(res, map.get(num));
            }
        }

        return res;
    }
}
