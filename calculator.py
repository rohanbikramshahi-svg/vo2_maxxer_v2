print("WELCOME TO VO2 MAXXER")

print("Your personal VO2 Max calculator")

name = input("Enter your name: ")
distance = float(input("Enter distance covered in 12 minutes (meters): "))

vo2_max = (distance - 504.9) / 44.73

print("\n----- YOUR RESULTS -----")
print("Name:", name)
print("Distance:", distance, "meters")
print("Estimated VO2 Max:", round(vo2_max, 2))
print("Keep training!")
