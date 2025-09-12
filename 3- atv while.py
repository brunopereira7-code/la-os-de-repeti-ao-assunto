import os 
os.system("cls") 

print("Maior e menor") 

while True:
    nota=int(input("Digite o numero:")) 
    if nota <0 or nota >=10:
        print(f"sua nota é {nota}")
        break
    
print("fim")