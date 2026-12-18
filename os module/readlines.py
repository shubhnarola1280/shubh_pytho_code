# f = open('word.txt','r')
# while True:
#     lines = f.readlines()
#     if not lines:
#         break
#     print(lines)

f = open('word.txt','w')
lines = ['line1\n','line2\n','line2\n']
f.write(lines)
f.close()

