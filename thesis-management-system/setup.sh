#!/bin/bash

echo "======================================"
echo " Thesis Management System Setup"
echo " Flask + SQLite Microservices"
echo "======================================"

# Check Python
if ! command -v python3 &> /dev/null
then
    echo "❌ Python3 is not installed."
    exit 1
fi

echo "✅ Python found"

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install API Gateway dependencies
echo "Installing API Gateway requirements..."
pip install -r api-gateway/requirements.txt

# Install service dependencies
SERVICES=(
  auth-service
  group-service
  document-service
  evaluation-service
  reporting-service
  analytics-service
)

for SERVICE in "${SERVICES[@]}"
do
  echo "Installing dependencies for $SERVICE..."
  pip install -r services/$SERVICE/requirements.txt
done

# Create .env if missing
if [ ! -f ".env" ]; then
  echo "Creating .env file..."
  cat <<EOT >> .env
FLASK_ENV=development
SECRET_KEY=changeme
DATABASE_FOLDER=database
GOOGLE_CLIENT_ID=your_client_id
GOOGLE_CLIENT_SECRET=your_client_secret
EOT
fi

echo "======================================"
echo "✅ Setup completed successfully!"
echo "Activate with: source venv/bin/activate"
echo "======================================"
