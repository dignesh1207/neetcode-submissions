class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
    //Bruteforce
        for(let i=0; i<nums.length; i++){
            for(let j=0; j<nums.length; j++){
                if(i === j){
                    continue;
                }
                if(nums[j]===nums[i]){
                    return true;
                }
                
            }
            

        }
        return false;




    }
}
