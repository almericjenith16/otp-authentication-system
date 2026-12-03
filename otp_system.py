import random
import time

print("=== OTP Authentication System ===")

# Step 1: Generate OTP
otp = random.randint(100000, 999999)

# (Simulation note only)
print("OTP has been sent to your registered device.")
print("(For real systems: SMS / Email)")

# Step 2: Start timer
start_time = time.time()

# Step 3: User enters OTP
user_otp = input("Enter the OTP: ")

# Step 4: End timer
end_time = time.time()
time_taken = end_time - start_time

# Step 5: Verify OTP
if time_taken > 30:
    print("❌ OTP expired")
elif user_otp == str(otp):
    print("✅ OTP Verified – Access Granted")
else:
    print("❌ Invalid OTP – Access Denied")
