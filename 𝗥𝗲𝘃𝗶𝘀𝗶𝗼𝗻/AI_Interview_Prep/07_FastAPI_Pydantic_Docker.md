# FastAPI, Pydantic, Docker and Deployment

**1. Why FastAPI?**
"It's fast, supports async, uses type hints with Pydantic for validation and generates API docs automatically."

**2. What is Pydantic?**
"It validates and parses data using Python type hints. I define a model class, and if the input doesn't match, I get a clear error."

**3. GET vs POST? Which status codes do you know?**
"GET is for reading data, and POST is usually for creating or sending data. 200 means success, 201 created, 400 bad request, 404 not found, 422 validation error and 500 server error."

**4. How do you handle errors in FastAPI?**
"Pydantic handles input validation. For expected errors I raise HTTPException with a proper status code, and for common custom errors I write exception handlers. I log the details but don't expose them to the user."

**5. How do you upload a file?**
"I use UploadFile with File. I'd also check the file type and size before processing it."

**6. Streamlit vs FastAPI?**
"Streamlit is great for building a quick UI or demo. FastAPI is for building a backend that other apps can call. They work well together."

**7. Docker image vs container?**
"An image is a read-only package with the code and dependencies. A container is a running instance of that image. The Dockerfile describes how to build the image."

**8. Why use Docker?**
"It keeps the environment consistent, so we avoid the 'it works on my machine' problem and deployment gets easier."

**9. How do you manage API keys?**
"I keep them in environment variables. Locally I use a .env file that's in .gitignore, and I share a .env.example without real values. If a key gets committed, I revoke it and create a new one."

**10. How would you deploy your app?**
"I'd containerize it, set the secrets on the hosting platform and deploy to something like Render or Hugging Face Spaces. Then I'd check the logs and test the live version."

**11. What Git commands do you use?**
"Clone, add, commit, push, pull, branch and merge. For team work, I'd make a branch and open a pull request."

**12. What is async, and when does it help? (new)**
"It lets the server handle other requests while one is waiting, for example on an LLM API call. It helps with I/O work, but not much with heavy CPU work."

**13. PUT vs PATCH? (new)**
"PUT usually replaces the whole resource, and PATCH updates only part of it."

**14. How would you scale to 10,000 users? (new)**
"First I'd measure where the bottleneck is. Then I'd run multiple instances behind a load balancer, add caching, push slow jobs to a queue, add rate limiting and monitor errors, latency and cost."
