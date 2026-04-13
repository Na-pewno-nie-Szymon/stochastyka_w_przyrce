import random
import numpy as np
import matplotlib.pyplot as plt



def population_state(population, b, d):
    u = random.uniform(0, 1)
    if u < b * population:
        return 1
    if u > 1 - (d * population):
        return -1
    else: return 0

def sim(n = 20, b= 0.02, d = 0.03, i0 = 5):

    vector = []

    for s in range(1000):
        sim = []
        i = i0   
        while i > 0:
            sim.append(i)
            i_next = population_state(i, b, d)
            if i == n:
                if i_next == 1:
                    pass
                else:
                    i += i_next
            else: i += i_next
        sim.append(i)
        vector.append(sim)
        #print(f'debug1 | {s}')

    # plt.figure(figsize=(8, 5))

    # for s in vector:
    #     plt.plot(s, linestyle='-', linewidth=2)

    # plt.xlabel('time')
    # plt.ylabel('population')
    # plt.grid(True, linestyle='--', alpha=0.7)

    # # Wyświetlenie wykresu
    # plt.show()

    return vector

def avg_death_time():
    # average death time: 250 | b = 0.02, d = 0.03
    t = 0
    n, i, b, d = 20, 20, 0.02, 0.03
    vector = sim(n, b, d, i)
    for s in vector:
        t += len(s) 
    print(f't = {t/len(vector)} | n = {n} | b = {b} | d = {d} | i0 = {i} |')

    # average death time: 800 | b = d = 0.025 
    t = 0
    n, i, b, d = 20, 20, 0.025, 0.025
    vector = sim(n, b, d, i)
    for s in vector:
        t += len(s) 
    print(f't = {t/len(vector)} | n = {n} | b = {b} | d = {d} | i0 = {i} |')

    # average death time: 6e5 | b = 0.03, d = 0.02
    t = 0
    n, i, b, d = 20, 20, 0.03, 0.02
    vector = sim(n, b, d, i)
    for s in vector:
        t += len(s) 
    print(f't = {t/len(vector)} | n = {n} | b = {b} | d = {d} | i0 = {i} |')

def oczekiwany_czas_wyginiecia():
    # average death time: 250 | b = 0.02, d = 0.03
    # # ale banger, nie wiem co sie dzieje
    # zaimplementuj:
    #
    # t1 = 1/d1 + suma(i=2 do n){(b1...bi-1)/(d1...di-1)} dla k = 1
    # tk = t1 + suma(s=1 do k-1){(d1...ds)/(d1...ds) * suma(i=s+1){(b1...bi-1)/(d1...di)}} dla k = 2, 3, 4, ... ,n
    #
    # powodzenia XDDD
    n, k, b, d = 20, 2, 0.02, 0.03

    if k == 1:
        t = 1/d
        suma = 0
        for i in range(2, k):
            pass

    # average death time: 800 | b = d = 0.025
    # average death time: 6e5 | b = 0.03, d = 0.02

#sim()
avg_death_time()

    




