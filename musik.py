import time
import sys

musik = (    
    ("senajan tresno iki", 0.13),
    ("tulus mung kanggo sliramu~~", 0.13),
    ("mung cukup tak dongake", 0.14),
    ("mugo urip bahagia", 0.15),
    ("bebrayannn", 0.14),   
    ("karo sing liyane", 0.14), 
)

delay = [0.8]

print("\n\n")

for i, (baris, delay_karakter) in enumerate(musik):

    for karakter in baris:
        print(karakter, end="")
        sys.stdout.flush()
        time.sleep(delay_karakter)

    time.sleep(delay[i % len(delay)])
    print()

print("\n BRDK DON'T CRY")