class Job:
    def __init__(self,id,deadline,profit):
        self.id = id
        self.deadline = deadline

        self.profit = profit
class Solution():
    def jobSequence(self,arr):
        n = len(arr)

        arr.sort(key = lambda x:x.profit,reverse = True)

        total_profit = 0
        count = 0

        max_deadline = -1


        for i in range(n):
            max_deadline = max(max_deadline,arr[i].deadline)

        hash_arr = [-1] * (max_deadline + 1)

        for i in range(n):
            for j in range(arr[i].deadline,0,-1):

                if hash_arr[j] == -1:
                    count += 1

                    hash_arr[j] = arr[i].id
                    total_profit += arr[i].profit

                    break
        return (count,total_profit)
s1 = Solution()

# Test Case 1
jobs1 = [Job(1, 4, 20), Job(2, 1, 10), Job(3, 1, 40), Job(4, 1, 30)]
print(s1.jobSequence(jobs1))  # Output: (2, 60)

# Test Case 2
jobs2 = [Job(1, 2, 100), Job(2, 1, 19), Job(3, 2, 27), Job(4, 1, 25), Job(5, 1, 15)]
print(s1.jobSequence(jobs2))