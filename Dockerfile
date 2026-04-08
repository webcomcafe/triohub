# 1. Inherit from the base image we built in the infrastructure folder
# Make sure the tag (3.14) matches what you defined in docker-compose.yml
FROM py-base:3.14

# 2. Set the working directory
WORKDIR /app

# 3. Install Python dependencies
# We copy requirements.txt first so Docker doesn't re-install libs 
# every time you change a line of Python code.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy your project code
COPY . .

# 5. Prepare static files for WhiteNoise
# This ensures they are ready even in your local dev environment
#RUN python manage.py collectstatic --noinput

# 6. Start the engine
# Gunicorn will automatically find your 'gunicorn.conf.py' in /app
CMD ["gunicorn"]