
---




# 🔀 Pull Request: [Service Name] - [Short Feature Description]

## 📄 Overview
- **Primary Service:** (e.g., auth-service, api-gateway)
- **Purpose:** 
- **Type of Change:** [ ] Bug Fix | [ ] New Feature | [ ] Refactor | [ ] Schema Update

---

## 🛰️ Microservice Impact
*Check all services affected by this PR:*
- [ ] `api-gateway` (Routes/Proxying)
- [ ] `auth-service` (Identity/Permissions)
- [ ] `group-service`
- [ ] `document-service`
- [ ] `evaluation-service`
- [ ] `reporting-service`
- [ ] `analytics-service`

---

## 🏗️ The Logic Journey (Step-by-Step)
*Describe the path of a request from the entry point to the final result.*

**1. Entry Point (Gateway):**
- [ ] New route added to `api-gateway/routes/`
- [ ] Proxy configured in `api-gateway/config.py`

**2. Request Flow:**
1. **User Action:** (e.g., User clicks 'Submit Thesis')
2. **Gateway:** (e.g., Gateway receives POST and forwards to `document-service`)
3. **Service Logic:** (e.g., `app.py` receives request, calls `db_utils.py`)
4. **Data Persistence:** (e.g., SQL query updates `thesis.db`)

---

## 🧵 Function Trace (Call-by-Call)
*Help the Team Lead follow the code execution order.*

1. `path/to/file` -> `function_name()`: Initiates the process.
2. `path/to/file` -> `helper_function()`: Processes data/validation.
3. `models/` -> `db.Model`: Final database interaction.

---

## 💾 Database & Environment Changes
- **New Tables/Columns:** (e.g., added `phone_number` to `UserAccount`)
- **New Env Vars:** (e.g., `SMTP_PASSWORD` added to `.env`)
- **Schema Updated:** [ ] Yes | [ ] No

---

## 🧪 Testing & Verification
- **Postman/Curl Command:** 
```bash
# Paste your test command here
```
- **Expected Response:** (e.g., HTTP 201 Created)

---

## ✅ Checklist
- [ ] Branch is synced with `main`.
- [ ] `Makefile` or `setup.sh` updated if new dependencies were added.
- [ ] No sensitive keys committed in `.env`.

---

## 👤 Contributor
**Name:** 
**Date:** 


---

# 2. The Example (How to fill it out)

Below is an example of how a developer on your team would fill this out for a change in the **Auth Service**.

### 🔀 Pull Request: Auth-Service - Add User Course Update

## 📄 Overview
- **Primary Service:** `auth-service`
- **Purpose:** Allow students to update their course information after registration.
- **Type of Change:** [x] New Feature | [ ] Bug Fix

---

## 🛰️ Microservice Impact
- [x] `api-gateway` (Needs to proxy the new PATCH route)
- [x] `auth-service` (Logic handling and DB update)

---

## 🏗️ The Logic Journey (Step-by-Step)

**1. Entry Point (Gateway):**
- Added `@auth_ui_bp.route('/auth/update-course')` to `api-gateway/routes/auth_routes.py` to allow the frontend to reach the backend.

**2. Request Flow:**
1. **User Action:** Student navigates to Profile and changes "BSCS" to "BSIT".
2. **Gateway:** Receives `PATCH` request; `auth_proxy` forwards the payload and JWT header to the Auth Service.
3. **Service Logic:** `services/auth-service/routes/auth_routes.py` receives request, extracts user ID from JWT.
4. **Data Persistence:** Calls `UserAccount.query.filter_by(id=uid).update({"course": new_course})`.

---

## 🧵 Function Trace (Call-by-Call)

1. `api-gateway/routes/auth_routes.py` -> `auth_proxy()`: Catches the incoming request and routes it to Port 5001.
2. `services/auth-service/routes/auth_routes.py` -> `update_profile()`: (New function) Validates the JWT and the input JSON.
3. `services/auth-service/models/user.py` -> `UserAccount`: Updates the `course` column in the SQLite database.

---

## 💾 Database & Environment Changes
- **New Tables/Columns:** None (used existing `course` column in `UserAccount` model).
- **New Env Vars:** None.
- **Schema Updated:** [ ] Yes | [x] No

---

## 🧪 Testing & Verification
- **Postman Command:** 
```bash
curl -X PATCH http://127.0.0.1:5000/auth/update-course \
     -H "Authorization: Bearer <TOKEN>" \
     -H "Content-Type: application/json" \
     -d '{"course": "BSIT"}'
```
- **Expected Response:** `{"msg": "Course updated successfully"}` (HTTP 200)

---

## ✅ Checklist
- [x] Branch is synced with `main`.
- [x] Tested locally using `make run`.
- [x] No sensitive keys committed.

---

## 👤 Contributor
**Name:** Juan Francisco Butiong
**Date:** 2025-12-23

---




