 
for i in range (1, 10, 2):
    print(f"increment: {i}")

print("After this line another for loop working ")

for i in range (10, 0, -1):
    print(f"Coundown : {i}")
print("Blast off !! Booooom")


# Nested for loop
print("Nested for loop")

for i in range (1, 4):
    print(f"Outer loop: {i}")

    for j in range (1, 3):
        print(f"Inner loop: {j}")

# Break and continue 

print("Break and Continue")

for i in range (10):
    if i == 5:
        print("Breaking the loop when reached at the number 5")
        break
    print(f"Number : {i}")

for i in range (10):
    if i == 5:
        print("Skipping the number 5 and print till the last")
        continue
    print(f"Number : {i}")    







#     for i in range (start, end-1, increment):
#         print(f"Number : {i}")
# '''


