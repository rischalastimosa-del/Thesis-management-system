thesis-management-system/
│
├── setup.sh                  # Linux / macOS setup script
├── setup.ps1                 # Windows setup script
├── .gitignore
├── .env                      # Environment variables (not committed)
├── README.md
│
├── api-gateway/
│   ├── app.py
│   ├── routes/
│   ├── config.py
│   └── requirements.txt
│
├── services/
│   ├── auth-service/
│   │   ├── app.py
│   │   ├── models/
│   │   ├── routes/
│   │   ├── database/
│   │   │   └── auth.db
│   │   └── requirements.txt
│   │
│   ├── group-service/
│   │   ├── app.py
│   │   ├── models/
│   │   ├── routes/
│   │   ├── database/
│   │   │   └── group.db
│   │   └── requirements.txt
│   │
│   ├── document-service/
│   │   ├── app.py
│   │   ├── models/
│   │   ├── storage/
│   │   ├── database/
│   │   │   └── documents.db
│   │   └── requirements.txt
│   │
│   ├── evaluation-service/
│   │   ├── app.py
│   │   ├── models/
│   │   ├── database/
│   │   │   └── evaluation.db
│   │   └── requirements.txt
│   │
│   ├── reporting-service/
│   │   ├── app.py
│   │   ├── exports/
│   │   ├── database/
│   │   │   └── reports.db
│   │   └── requirements.txt
│   │
│   └── analytics-service/
│       ├── app.py
│       ├── database/
│       │   └── analytics.db
│       └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── css/
│   ├── js/
│   └── assets/
│
├── shared/
│   ├── auth_utils.py          # JWT validation helpers
│   ├── schemas.py             # Shared request/response schemas
│   └── constants.py
│
└── venv/                      # Virtual environment (ignored in Git)
