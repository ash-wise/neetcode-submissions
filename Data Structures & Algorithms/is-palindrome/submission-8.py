class Solution:
    def isPalindrome(self, s: str) -> bool:
        basket = []

        new = s.lower()

        for x in new:
            if x.isalnum():    #syntex error with .isalnum()
                basket += x     #why there is += x is there? without [] i used like basket=[x]

        left,right = 0, len(basket)-1 

        #for x in join:    why have used for 
        while left <= right:
            if basket[left] == basket[right]:
                left += 1  #forgot to use equal
                right -= 1
            else:
                return False
        return True

