class Solution(object):
    def reverse(self, x):
        a=x
        rev=0
        sign=-1 if a<0 else 1
        a=abs(x)
        while a>0:
            digit=a%10
            a=a/10
            limit= 2**31 if sign==-1 else 2**31-1
            if rev>(limit-digit)//10:
                return 0;
            rev=rev*10+digit
            
        rev=rev*sign
        return rev;



        