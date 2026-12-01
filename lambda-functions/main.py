# #normal function using def keyword
# def square(number):
#     return number * number

# print(square(5))
# print(square(8))

# ####################
# #lambda function syntax
# #lambda arguments: expression
# square_lambda = lambda number: number * number
# print(square_lambda(5))
# print(square_lambda(8))

# #lambda function with multiple arguments
# add = lambda x, y: x + y
# print(add(5, 3))

# ##############################################

# #difference between normal function and lambda function
# # Normal function 
# def calculate_discount(premium):
#     return premium * 0.90

# print(calculate_discount(25000))

# # Lambda function 
# calculate_discount_lambda = lambda premium: premium * 0.90
# print(calculate_discount_lambda(25000))

# #let's see another real-life example of lambda function
# policies = [
#     {"customer": "Ravi", "premium": 25000},
#     {"customer": "Amit", "premium": 40000},
#     {"customer": "Sneha", "premium": 15000}
# ]

# print(policies)

# discount = lambda policy: policy * 0.90
# print(discount(25000))
# print(discount(40000))
# print(discount(15000))

# #########################################################
# # map() function with lambda function
# premiums = [25000, 40000, 15000]
# discounted_premiums = list(map(lambda premium: premium * 0.90, premiums))
# print(discounted_premiums)

# #filter() function with lambda function
# high_premiums = list(filter(lambda premium: premium > 20000, premiums))
# print(high_premiums)

# #sorted() function with lambda function
# sorted_premiums = sorted(premiums, key=lambda premium: premium)
# print(sorted_premiums)

# ######################################################################
# #lambda function with pandas DataFrame
# import pandas as pd
# data = {
#     "customer": ["Ravi", "Amit", "Sneha"],
#     "premium": [25000, 40000, 15000]
# }
# df = pd.DataFrame(data)
# print(df)
# print()
# #apply() function with lambda function
# df["discounted_premium"] = df["premium"].apply(lambda premium: premium * 0.90)
# print(df)
# print()

# #groupby() function with lambda function
# grouped = df.groupby("customer").agg({"premium": "sum", "discounted_premium": "sum"})
# print(grouped)



##################################################################
# #normal function using def keyword
# def square(number):
#     return number * number
# print(square(5))
# #labda function 
# square_lambda = lambda number: number * number
# print(square_lambda(5))

# #lambda arguments: expression

# add = lambda x, y: x + y
# print(add(5, 3))


# def calculate_discount(premium):
#     return premium * 0.90
# print(calculate_discount(25000))

# #lambda function
# calculate_discount = lambda premium: premium * 0.90
# print(calculate_discount(25000))

# policies = [
#     {"customer": "Ravi", "premium": 25000},
#     {"customer": "Amit", "premium": 40000},
#     {"customer": "Sneha", "premium": 15000}
# ]
# discount = lambda policy: policy * 0.90
# print(discount(25000))
# print(discount(40000))
# print(discount(15000))

# #map() function with lambda function
# premiums = [25000, 40000, 15000]
# discounted_premiums = list(map(lambda premium: premium * 0.90, premiums))
# print(discounted_premiums)

# # filter() function with lambda function
# high_premiums = list(filter(lambda premium: premium > 20000, premiums))
# print(high_premiums)

# #sorted() function with lambda function
# policies = [
#     {"customer": "Ravi", "premium": 25000},
#     {"customer": "Amit", "premium": 40000},
#     {"customer": "Sneha", "premium": 15000}
# ]
# sorted_policies = sorted(policies, key=lambda policy: policy["premium"])
# print(sorted_policies)
########################################################################
import pandas as pd
#python -m pip install pandas

data = {
    "customer": ["Ravi", "Amit", "Sneha"],
    "premium": [25000, 40000, 15000],
    "product": ["Life", "Health", "Auto"],
    "coverage": [100000, 50000, 20000],
    "status": ["Active", "Inactive", "Active"]
}

df = pd.DataFrame(data)
print(df)
print()
df["discounted_premium"] = df["premium"].apply(lambda premium: premium * 0.90)
print(df)

#groupby() function with lambda function
import pandas as pd
df = pd.DataFrame({
    "customer": ["Ravi", "Amit", "Sneha", "Ravi", "Amit"],
    "policyType": ["Life", "Health", "Auto", "Health", "Life"],
    "premium": [25000, 40000, 15000, 30000, 35000]
})

result =df.groupby("policyType")["premium"].sum()
print(result)