st = input("enter your message")
words = st.split(" ")
code = True
if(code):
    nword = []
    for word in words:
        if(len(word)>3):

         r1 = "abc"
         r2 = "def"
         stnew = r1 + word[1:] + word[0] + r2
         nword.append(stnew)
        else:
           stnew = word[ ::-1]
    print(" ".join(nword))
else:
   nword = []
   for word in words:
           if(len(word)>3):
            stnew = word[3:-3]
            stnew = stnew[-1] + stnew[0:-1]
            nword.append(stnew)
           else:
              stnew = word[ ::-1]
   print(" ".join(nword))
         

   