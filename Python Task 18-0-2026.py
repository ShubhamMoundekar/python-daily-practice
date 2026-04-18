#!/usr/bin/env python
# coding: utf-8

# ### Python Task

# In[6]:


Name = "Shubham"
Age = 23
City = "Nagpur"
    
print(f"My Name is {Name} and I am {Age} years old & I am from {City}")


# In[10]:


Num = 456
Num1 = 516
Num2 = Num + Num1
print("Num is",Num, "& Num1 is",Num1,"Total is",Num2)

Sub = 7536
Sub1 = 983
Sub2 = Sub - Sub1
print("Sub is",Sub,"Sub1 is",Sub1,"& Total is",Sub2)


# In[11]:


Val = 856
Val1 = 96
Val2 = Val * Val1
print("Val is",Val,"Val1 is",Val1,"& Ans is",Val2)

Div = 7856
Div1 = 939
Div2 = Div / Div1
print("Div is",Div1,"Div1 is",Div1,"Total is",Div2)


# In[19]:


Values = int(input("Enter number"))

if Values % 2 == 0:
    print("Even")
else:
    print("Odd")




# In[21]:


Number = list(range(1,20))

odd_number = []
for run in Number:
    if run % 2 != 0:
        odd_number.append(run)
print("Odd_number",odd_number)


# In[24]:


E_v = list(range(1,30))

Even_number = []
for E in E_v:
    if E % 2 == 0:
        Even_number.append(E)
print("Even_number",Even_number)


# In[25]:


Nu_m = [45,89,3,3,65,42,19,76]
print(max(Nu_m))


# In[28]:


Va_l = list(range(1,30))

for n in Va_l:
    if n % 2 == 0:
      print(n)
    
for n in Va_l:
    if n % 3 == 0:
        print(n)


# In[33]:


srt = "Shubham moundekar"
print("".join(reversed(srt)))
print(len(srt))


# In[45]:


Login_id = input(" Enter Id")
Password = int(input(" Enter Password"))

if Login_id == "J083472" and Password == 10228:
    print("Correct Id and Password")
else:
    print("Wrong Id and Wrong Password")


# In[ ]:




