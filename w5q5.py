words=list(input("enter any string:\n"))
word_dict=dict.fromkeys(words)
for key in word_dict:
    word_dict[key]=words.count(key)
print(word_dict)
    
    
