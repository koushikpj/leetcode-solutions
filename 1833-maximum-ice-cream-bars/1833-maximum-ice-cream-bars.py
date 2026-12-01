class Solution:
    def maxIceCream(self, costs: List[int], coins: int) -> int:
        costs.sort() 
        no_of_icecream = 0 
        for i in range(len(costs)):
            if costs[i]>coins:return no_of_icecream 
            else:
                coins-=costs[i] 
                no_of_icecream+=1 
                continue 
        return no_of_icecream
        