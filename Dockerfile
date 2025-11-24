# ---------------------------
# 1. Use official Python image
# ---------------------------
    FROM python:3.10-slim

    # ---------------------------
    # 2. Set working directory
    # ---------------------------
    WORKDIR /app
    
    # ---------------------------
    # 3. Copy only requirement first (for caching)
    # ---------------------------
    COPY requirements.txt .
    
    # ---------------------------
    # 4. Install dependencies
    # ---------------------------
    RUN pip install --no-cache-dir -r requirements.txt
    
    # ---------------------------
    # 5. Copy the rest of your code
    # ---------------------------
    COPY . .
    
    # ---------------------------
    # 6. Expose port 8000
    # ---------------------------
    EXPOSE 8000
    
    # ---------------------------
    # 7. Start the FastAPI server
    # ---------------------------
    CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
    