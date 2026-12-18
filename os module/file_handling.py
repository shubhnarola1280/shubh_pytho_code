# FOR READING
# f = open('word.txt','r')

# text = f.read()
# print(text)
# f.close()

# FOR WRITING
# f = open('word.txt','w')

# text = f.write('hello  word')
# f.close()

# FOR APPEND
f = open('word.txt','a')

text = f.write()
f.close()

# with statement

with open('word.txt', 'a') as f:
    f.write('hello word')