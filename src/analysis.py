#!/usr/bin/env python
# coding: utf-8

# # Week 1 Employee Analysis

# ## Load data

# In[1]:


import pandas as pd
emp = pd.read_csv("../data/employees.csv")
emp.head()


# ## Clean data

# In[3]:


emp = emp.drop_duplicates()
emp["salary"] = emp["salary"].fillna(emp["salary"].median())
emp.info()


# ## Department summary

# In[4]:


get_ipython().run_line_magic('timeit', '-n 1 -r 1 emp.groupby("department")["salary"].mean()')
emp.groupby("department")["salary"].agg(["count", "mean", "max"])


# ## Findings
# 
# - After removing the duplicate row, 8 employees remain.
# - Two missing salaries were filled with the median of 56,000.
# - IT is the largest department with 3 employees.

# In[ ]:




