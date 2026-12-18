# dic = {
#     1:"shubh",
#     2:"darshan",
#     3:"kajalben",
#     4:"rajivbhai"
# }
# # ye output e error dega
# print(dic[1])
# # ye nahi dega
# print(dic.get(3))
# print(dic.keys())
# print(dic.values())
dic = {1:'shubh',2:'darshan',3:'kajalben',4:'rajibhai'}
# print(dic[1])
# print(dic.values())

# for key in dic.keys():
#     print(dic[key])

for key in dic.keys():
    print(f"the number is {key} and values is {dic[key]}")

# dic.item() akhi dictionary print thay
for key,value in dic.items():
    print(f"the number is {key} and values is {value}")