#!/usr/bin/env python
# coding: utf-8

# #Team5
# 

# #1. Input

# In[ ]:


principal = float(input("Enter the principal amount: "))
annual_rate = float(input("Enter the annual interest rate: "))
times_compounded = int(input("Enter the number of times interest is compounded per year: "))
years = float(input("Enter the number of years: "))


# #2. Process

# In[ ]:


rate = annual_rate / 100
amount = principal * (1 + rate / times_compounded) ** (times_compounded * years)


# #3. Output

# In[ ]:


print(f"The amount in the account after {years:g} years is ${amount:,.2f}")

