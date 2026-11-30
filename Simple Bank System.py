# Leetcode Link: https://leetcode.com/problems/simple-bank-system/
# Category: Simulation, Design

'''
Super simple and straugthforward problem just rememeber to note 
that what happens when we do not have enough money to wi
widthraw and what happens when we cannot transfer cause we do not have that kind of money 
actually an array not even a hadhmao 

time and space complexity is O(1) for all the operations.
'''
class Bank:

    def __init__(self, balance: list[int]):
        self.balance = balance
        

    def transfer(self, account1: int, account2: int, money: int) -> bool: 
        n = len(self.balance)
        if account1 > n or account2 > n or self.balance[account1 - 1] < money: 
            return False 
        self.balance[account1 - 1] -= money 
        self.balance[account2 - 1] += money
        return True 
        

    def deposit(self, account: int, money: int) -> bool:
        n = len(self.balance)

        if account > n: 
            return False 
        
        self.balance[account - 1] += money 
        return True 
        

    def withdraw(self, account: int, money: int) -> bool:
        n = len(self.balance)
        if account > n or self.balance[account - 1] < money:
            return False
        
        self.balance[account -1] -= money
        return True 
        


# Your Bank object will be instantiated and called as such:
# obj = Bank(balance)
# param_1 = obj.transfer(account1,account2,money)
# param_2 = obj.deposit(account,money)
# param_3 = obj.withdraw(account,money)