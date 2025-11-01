import math

def f(savings,yearlyInterestAsPercent,amountOfDays):
    dailyInterest = (yearlyInterestAsPercent / 100) / 365
    interest = 0
    for i in range(amountOfDays):
        interest += savings * dailyInterest
        toCollectThatDay = math.floor(interest)
        savings += toCollectThatDay
        interest -= toCollectThatDay
    return savings + interest

#print(f(1000,3.5,365*31))
x = 1 # X es la cantidad inicial de tron invertido
years = 40 # years es la cantidad de anos
anualInterestInPerCent = 3.5 # El interes anual en porcentaje
a = []
for i in range(1,years):
    a.append(f(x,anualInterestInPerCent,365*i) / x)

print("Profit per year compared to start")
for i in range(len(a)):
    print(i,a[i])

b = []
for i in range(1,len(a)):
   b.append(a[i]-a[i-1])

print("Profit Growth compared to previous year")
for i in range(len(b)):
    print(i+1,b[i])