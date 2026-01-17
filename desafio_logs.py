sentence = input("Digite aqui a frase:\n").lower()
words = sentence.split()
count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1
        
for palavra, qtd in sorted(count.items(), key=lambda x: x[1], reverse=True):
    print(f"{palavra}: {qtd}")

print("Bota pra moer")



print("Python")