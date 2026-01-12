Frontend (HTML / CSS / JavaScript)
            |
            |  REST API (JSON)
            v
        API Gateway
        (Flask :5000)
            |
            |  Request Routing
            v
-------------------------------------------------
|               Microservices                  |
|                                              |
|  Auth Service        :5001  (SQLite)         |
|  Group Service       :5002  (SQLite)         |
|  Document Service    :5003  (SQLite)         |
|  Evaluation Service  :5004  (SQLite)         |
|  Reporting Service   :5005  (SQLite)         |
|  Analytics Service   :5006  (SQLite)         |
|                                              |
-------------------------------------------------
