# --- Configuration Variables ---
# Use 'bash' explicitly for complex shell commands and traps
SHELL := /bin/bash 

# List of service directories (relative to the root)
SERVICES := \
	api-gateway \
	services/auth-service \
	services/group-service \
	services/document-service \
	services/evaluation-service \
	services/reporting-service \
	services/analytics-service

# Virtual environment directory name
VENV_DIR := venv
PYTHON := $(VENV_DIR)/bin/python
SETUP_SCRIPT := setup.sh

# --- Global Target: Default ---
# 'make' with no arguments will display help
.PHONY: all
all: help

# --- Target: help ---
.PHONY: help
help:
	@echo "Thesis Management System (Microservices) Make Commands:"
	@echo ""
	@echo "  make setup     : Runs the setup script ($(SETUP_SCRIPT)) to create venv and install dependencies."
	@echo "  make run       : Starts all microservices in the foreground. Press Ctrl+C to stop all."
	@echo "  make stop      : Forces termination of all processes started by 'make run' (if they are still running)."
	@echo "  make status    : Lists all currently running microservice processes."
	@echo "  make clean     : Removes the virtual environment and all SQLite databases (DANGER!)"
	@echo "  make venv      : Creates and activates the virtual environment (part of setup)."

# --- Target: setup ---
.PHONY: setup
setup:
	@echo "--- Running Setup Script ---"
	@if [ -f "$(SETUP_SCRIPT)" ]; then \
		chmod +x $(SETUP_SCRIPT); \
		./$(SETUP_SCRIPT); \
	else \
		echo "ERROR: $(SETUP_SCRIPT) not found. Cannot proceed with setup."; \
		exit 1; \
	fi

# --- Target: run (Start All Services) ---
.PHONY: run
run: $(VENV_DIR)
	@echo "--- Starting Thesis Management System Microservices ---"
	@echo "Activating virtual environment..."
	@. $(VENV_DIR)/bin/activate; \
	\
	echo "Setting up cleanup trap..."; \
	PIDS=(); \
	\
	cleanup() { \
		echo -e "\n\n\033[33m[INFO]\033[0m Caught signal (Ctrl+C). Shutting down all services..."; \
		if [ $${#PIDS[@]} -gt 0 ]; then \
			kill $${PIDS[@]} 2>/dev/null; \
		fi; \
		sleep 1; \
		echo -e "\033[32m[INFO]\033[0m All microservices have been stopped."; \
		exit 0; \
	}; \
	\
	trap cleanup SIGINT SIGTERM; \
	\
	echo -e "\n\033[34m[INFO]\033[0m Launching services..."; \
	for service_path in $(SERVICES); do \
		service_name=$$(basename $$service_path); \
		if [ -f "$$service_path/app.py" ]; then \
			$(PYTHON) "$$service_path/app.py" & \
			PIDS+=($$!); \
			echo -e " \033[32m[OK]\033[0m Started \033[1m$$service_name\033[0m (PID: $$!)"; \
		else \
			echo -e " \033[33m[SKIP]\033[0m $$service_name: app.py not found in $$service_path. Skipping."; \
		fi; \
	done; \
	\
	echo -e "\n\033[34m[INFO]\033[0m Services are running. Press \033[1mCtrl+C\033[0m to stop all services simultaneously."; \
	wait

# --- Target: status (List Running Services) ---
.PHONY: status
status:
	@echo "--- Running Thesis Management System Microservices Status ---"
	# Search for processes that match the python run command for any service
	@ps aux | grep -E 'python.*(api-gateway|services/.*)/app.py' | grep -v grep | awk '{print "PID: "$$2" | CMD: "$$11" "$$12}'
	@echo "------------------------------------------------------------"
	@if [ -z "$$(ps aux | grep -E 'python.*(api-gateway|services/.*)/app.py' | grep -v grep)" ]; then \
		echo -e "\033[33m[WARNING]\033[0m No microservice processes found running."; \
	else \
		echo -e "\033[32m[INFO]\033[0m Listing complete."; \
	fi

# --- Target: stop (Force Stop) ---
.PHONY: stop
stop:
	@echo "--- Stopping all Python/Flask services (Force) ---"
	pkill -f 'python.*(api-gateway|services/.*)/app.py'
	@echo "Termination signal sent to relevant processes. Run 'make status' to verify."

# --- Target: clean (Remove databases and venv) ---
.PHONY: clean
clean:
	@echo "--- Cleaning Project Environment ---"
	@echo "Removing Virtual Environment ($(VENV_DIR))..."
	rm -rf $(VENV_DIR)

	@echo "Removing SQLite Databases..."
	find . -type f -name "*.sqlite" -delete
	find . -type f -name "*.db" -delete
	
	@echo "Cleanup Complete. Run 'make setup' to start fresh."

# --- Target: venv (Dependency for 'run' target) ---
# Ensures the virtual environment exists before trying to run the services
$(VENV_DIR):
	@if [ ! -d "$(VENV_DIR)" ]; then \
		echo "Virtual environment ($(VENV_DIR)) not found. Please run 'make setup' first."; \
		exit 1; \
	fi