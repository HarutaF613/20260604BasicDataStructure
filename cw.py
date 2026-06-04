l = [1,2,3]
t = (1,2,3)

print(l)
print(t)

l[1] = 4
print(l)
#t[1] = 4
print(t)

#Once you have created the tupple, modification is not allowed in the tupple.

dic = {
    "apple" : 1,
    "banana" : 2,
    "orange" : 3
}
print(dic.keys())
print(dic.values())

dic["orange"] = 4
print(dic["orange"])

dic["berry"] = 5
print(dic)

#Keys should be unique , values can be repeated

v1 = "Forty years of modern art 1945-1985"
dic2 = {
    "a" : 0,
    "e" : 0,
    "i" : 0,
    "o" : 0,
    "u" : 0
}
for letter in v1:
    if letter == "a":
        dic2["a"] += 1
    elif letter == "e":
        dic2["e"] += 1
    elif letter == "i":
        dic2["i"] += 1
    elif letter == "o":
        dic2["o"] += 1
    elif letter == "u":
        dic2["u"] += 1
print(dic2)

dic3_l = ["cat","act","tac","care","race","acre","steal","least","tales","teals","tesla","opts","spot","post","tops","pots"]
dic3_d = {}
for word in dic3_l:
    testl = list(word)
    testl.sort()
    #print(testl)
    testl = "".join(map(str, testl))
    #print(testl)

    if testl in dic3_d:
        new_list = dic3_d[testl]
        new_list.append(word)
        dic3_d[testl] = new_list
    else:
        dic3_d[testl] = [word]

print(dic3_d)

text_in = "My name is Haruta Fujimoto. This is my phone number 1234567890 and this is my e-mail ID abcdef@gmail.com"
#text_list = list(text_in)
dic4 = {
    "Vowel" : 0,
    "Consonant" : 0,
    "Numbers" : 0,
    "Symbols" : 0
}
for letter in text_in:
    if letter != " ":
        if letter.lower() in "aeiou":
            dic4["Vowel"] += 1
        elif letter in "0123456789":
            dic4["Numbers"] += 1
        elif letter in "-@." :
            dic4["Symbols"] += 1
        else:
            dic4["Consonant"] += 1
print(dic4)
#print(text_list)

text_in2 = "i am in Japan right now. I am 14"
ans_list = list(text_in2)
flag = False
i = 0
for letter in ans_list:
    if not flag:
        if letter == " ":
            flag = True 
    else:
        ans_list[i] = letter.upper()
        flag = False
    i += 1
ans_list[0] = ans_list[0].upper()
print("".join(map(str, ans_list)))

text_in3 = "First phone number is 123456789 Second phone number is 1234567890 Third phone number is 0123456789"
con = 0
others = []
tens = []
i2 = 0
text_list3 = text_in3.split()
print(text_list3)

for letters in text_list3:
    flag2 = True
    for letter in letters:
        if letter not in "1234567890":
            flag2 = False
    if flag2:
        if len(letters) == 10:
            tens.append(letters)
        else:
            others.append(letters)

print(others)
print(tens)