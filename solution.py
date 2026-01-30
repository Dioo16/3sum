from typing import List
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        possible_solutions = []
        solutions = []
        for index_number, number in enumerate(nums):
            for index_num, num in enumerate(nums):
                if number == num and index_number == index_num:
                    continue
                missed_number = number + num
                if missed_number < 0:
                    missed_number = abs(missed_number)
                else:
                    missed_number = -missed_number

                if missed_number in nums and nums.index(missed_number) != index_number and nums.index(missed_number) != index_num:
                    if set([number, num, missed_number]) not in possible_solutions:
                        possible_solutions.append(set([number, num, missed_number]))
                        solutions.append([number, num, missed_number])
                    

        return solutions
test = Solution()
test.threeSum([-1,0,1,2,-1,-4])