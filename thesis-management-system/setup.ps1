Write-Host "======================================"
Write-Host " Thesis Management System Setup"
Write-Host " Flask + SQLite Microservices"
Write-Host "======================================"

# Check Python
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Python is not installed."
    exit 1
}

Write-Host "✅ Python found"

# Create virtual environment
Write-Host "Creating virtual environment..."
python -m venv venv

# Activate venv
.\venv\Scripts\Activate.ps1

# Upgrade pip
python -m pip install --upgrade pip

# Install API Gateway dependencies
Write-Host "Installing API Gateway requirements..."
pip install -r api-gateway\requirements.txt

# Install service dependencies
$services = @(
  "auth-service",
  "group-service",
  "document-service",
  "evaluation-service",
  "reporting-service",
  "analytics-service"
)

foreach ($service in $services) {
    Write-Host "Installing dependencies for $service..."
    pip install -r services\$service\requirements.txt
}

# Create .env if missing
if (-not (Test-Path ".env")) {
@"
FLASK_ENV=development
SECRET_KEY=changeme
DATABASE_FOLDER=database
GOOGLE_CLIENT_ID=your_client_id
GOOGLE_CLIENT_SECRET=your_client_secret
"@ | Out-File -Encoding UTF8 .env
}

Write-Host "======================================"
Write-Host "✅ Setup completed successfully!"
Write-Host "Run: .\venv\Scripts\Activate.ps1"
Write-Host "======================================"
