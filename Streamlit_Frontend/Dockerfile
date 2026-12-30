# Streamlit_Frontend/Dockerfile

FROM python:3.10.8

# Create app directory
RUN mkdir -p /app/frontend

# Copy only the contents of Streamlit_Frontend into /app/frontend
COPY Streamlit_Frontend/ /app/frontend

# Set working directory
WORKDIR /app/frontend

# Install dependencies
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Expose the Streamlit default port
EXPOSE 8501

# Start the Streamlit app
ENTRYPOINT ["streamlit", "run"]
CMD ["Hello.py"]
