import threading
import time

def print_numbers():
    for i in range(5):
        time.sleep(1)
        print(f"Number:{i}")

def print_letters():
    for letter in ['A','B','C','D','E']:
        time.sleep(2)
        print(f"letter :{letter}")

#create threads

t1 = threading.Thread(target = print_numbers)
t2 = threading.Thread(target = print_letters)

#start the threads

t1.start()
t2.start()

#wait for them to finish
t1.join()
t2.join()

print("Done!")