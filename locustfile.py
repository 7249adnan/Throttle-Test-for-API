from locust import HttpUser, task, between,constant
import random

from bs4 import BeautifulSoup


class HighVolumeSignupUser(HttpUser):
    # ⚡ Ultra-fast: 100 requests per second per user
    wait_time = constant(0)  # 100 requests per second per user
    
    def on_start(self):
        # Pre-generate large pool of test data
        self.email_pool = [f"test{i}@example.com" for i in range(1, 10001)]
        self.username_pool = [f"user{i}" for i in range(1, 10001)]
        self.index = 0

    @task
    def blast_requests(self):
        # Use pre-generated data for maximum speed
        if self.index >= len(self.email_pool):
            self.index = 0
            
        email = self.email_pool[self.index]
        username = self.username_pool[self.index]
        self.index += 1
        
        form_data = {
            "action": "verify_otp",
            "username": username,
            "email": email,
            "password": "testpassword123",
            "confirmPassword": "testpassword123",
        }
        
        # Remove print statements for maximum speed
        self.client.post("/account/api/signup/", 
                        json=form_data,
                        name="verify_otp")
        
#     # locust -f locustfile.py --users 1 --spawn-rate 1 --run-time 1m #this is command to run


# # settings.py - ADD THESE SETTINGS
# SESSION_ENGINE = "django.contrib.sessions.backends.cache"
# SESSION_CACHE_ALIAS = "default"
# SESSION_COOKIE_AGE = 300  # 5 minutes

# # # Use database cache as fallback
# # CACHES = {  
# #     "default": {
# #         "BACKEND": "django.core.cache.backends.db.DatabaseCache",
# #         "LOCATION": "django_cache_table",
# #     }
# # }

# # Or use memory cache for even better performance
# CACHES = {
#     "default": {
#         "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
#         "LOCATION": "unique-snowflake",
#     }
# }


# class DebugSignupUser(HttpUser):
#     wait_time = between(0.5, 1)  # Slower for debugging
    
#     @task
#     def debug_single_request(self):
#         email = "test1@example.com"
#         username = "testuser1"
        
#         # Just test OTP request first
#         form_data = {
#             "action": "verify_otp",
#             "username": username,
#             "email": email,
#             "password": "testpassword123",
#             "confirmPassword": "testpassword123",
#         }
        
#         print(f"Sending OTP request for: {email}")
        
#         with self.client.post("/account/api/signup/", 
#                              json=form_data,
#                              catch_response=True) as response:
            
#             print(f"Response status: {response.status_code}")
#             print(f"Response text: {response.text}")
            
#             if response.status_code == 200:
#                 response.success()
#                 print("✅ OTP request successful")
#             else:
#                 response.failure(f"Failed: {response.status_code}")

#     # locust -f locustfile.py --users 1 --spawn-rate 1 --run-time 1m



# class SignupFlowUser(HttpUser): 
    
#     wait_time = between(1, 3)
    
#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#         self.session_data = {}  # Store session data for each user

#     @task
#     def complete_signup_flow(self):
#         """Complete OTP verification and signup flow"""
#         email = f"test{random.randint(1,10000)}@example.com"
#         username = f"user{random.randint(1,10000)}"
        
#         # Step 1: Request OTP
#         self.request_otp(email, username)
        
#         # Step 2: Validate OTP (using the same OTP we know was sent)
#         self.validate_otp(email, username, "111111")  # Using the test OTP

#     def request_otp(self, email, username):
#         """Step 1: Request OTP verification"""
#         form_data = {
#             "action": "verify_otp",
#             "username": username,
#             "email": email
#         }
        
#         with self.client.post("/account/api/signup/", 
#                              json=form_data,
#                              catch_response=True) as response:
            
#             if response.status_code == 200:
#                 response.success()
#                 print(f"OTP sent to: {email}")
#                 # Store session info for this user
#                 self.session_data[email] = {
#                     "username": username,
#                     "otp_sent": True
#                 }
#             elif response.status_code == 429:
#                 response.success()  # Throttling is expected
#                 print(f"Throttling at OTP request for: {email}")
#             else:
#                 response.failure(f"OTP request failed: {response.status_code}")

#     def validate_otp(self, email, username, otp):
#         """Step 2: Validate OTP and complete signup"""
#         form_data = {
#             "action": "validate_otp",
#             "username": username,
#             "email": email,
#             "password": "testpassword123",
#             "confirmPassword": "testpassword123",
#             "otp": otp
#         }
        
#         with self.client.post("/account/api/signup/", 
#                              json=form_data,
#                              catch_response=True) as response:
            
#             if response.status_code == 201:
#                 response.success()
#                 print(f"Signup successful for: {email}")
#             elif response.status_code == 429:
#                 response.success()  # Throttling is expected
#                 print(f"Throttling at OTP validation for: {email}")
#             else:
#                 response.failure(f"OTP validation failed: {response.status_code}")
#                 print(f"Failed response: {response.text}")

#     @task(1)
#     def test_direct_signup_without_otp(self):
#         """Test what happens when trying to signup without OTP verification"""
#         email = f"direct{random.randint(10000,20000)}@example.com"
#         username = f"directuser{random.randint(1,10000)}"
        
#         form_data = {
#             "action": "signup",
#             "username": username,
#             "email": email,
#             "password": "testpassword123",
#             "confirmPassword": "testpassword123"
#         }
        
#         with self.client.post("/account/api/signup/", 
#                              json=form_data,
#                              catch_response=True) as response:
            
#             if response.status_code == 400 and "OTP not verified" in response.text:
#                 response.success()  # Expected behavior
#                 print(f"Correctly blocked direct signup for: {email}")
#             else:
#                 response.failure(f"Unexpected response: {response.status_code}")

