# FastAPI, Pydantic, Docker and Deployment

**1. Why FastAPI?** Fast, async, auto docs (Swagger), type hints + Pydantic validation.
**2. Pydantic?** Data validation/parsing via type hints; BaseModel, Field validators, nested models, serialization.
**3. GET vs POST, status codes?** GET reads; POST sends data. 200 OK, 201 Created, 400 bad request, 404 not found, 422 validation error, 500 server error.
**4. How do you handle errors in FastAPI?** HTTPException, custom exception handlers, validation by Pydantic.
**5. File upload?** `UploadFile` + `File(...)`.
**6. Streamlit vs FastAPI?** Streamlit: quick UI for demos/ML apps. FastAPI: backend API other apps can call. (Facial Emotion project uses both.)
**7. Docker: image vs container?** Image = blueprint (read-only). Container = running instance. Dockerfile defines steps (FROM, COPY, RUN, CMD).
**8. Why Docker?** Same environment everywhere ("works on my machine" fix).
**9. Env variables / API keys?** `.env` + `.gitignore`; never commit keys. Provide `.env.example`.
**10. How would you deploy your app?** Docker image -> Render/Railway/HF Spaces/Streamlit Cloud; FastAPI backend + Streamlit frontend.
**11. Git basics?** clone, add, commit, push, branch, merge, pull request, .gitignore.
