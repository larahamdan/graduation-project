# CareerPath AI — Backend API Integration Guide

## 1. Overview

CareerPath AI uses a Python FastAPI backend connected to PostgreSQL. The backend provides user authentication, student profile management, CV analysis, AI-powered career recommendations, and personalized learning roadmaps.

**Local Backend URL:** `http://127.0.0.1:8002`

**Swagger API Documentation:** `http://127.0.0.1:8002/docs`

The frontend must communicate with a running FastAPI server using HTTP requests.

## 2. Authentication

### Register a user

**POST `/auth/register`**

Request body:

```json
{
  "full_name": "Example Student",
  "email": "student@example.com",
  "password": "ExamplePassword123!"
}
```

A successful registration returns HTTP `201 Created`.

### Login

**POST `/auth/login`**

Request body:

```json
{
  "email": "student@example.com",
  "password": "ExamplePassword123!"
}
```

The backend returns an access token:

```json
{
  "access_token": "GENERATED_JWT_TOKEN",
  "token_type": "bearer"
}
```

The frontend must include the token when calling protected endpoints:

```http
Authorization: Bearer GENERATED_JWT_TOKEN
```

JWT access tokens currently expire after 30 minutes.

### Get current account

**GET `/auth/me`**

Requires authentication.

Returns the authenticated user's ID, name, and email.

## 3. Student Profiles

### Create student profile


### Create student profile

**POST `/students`**

Requires JWT authentication.

Content-Type: application/json

Request body:

```json
{
  "name": "Sara Ahmed",
  "major": "Computer Engineering",
  "skills": [
    "Python",
    "SQL",
    "HTML"
  ],
  "target_role": "Backend Developer",
  "weekly_study_hours": 10
}
```

All five fields are required.

Field descriptions:
- name: Student's full name (string)
- major: Student's academic major (string)
- skills: List of skills (array of strings)
- target_role: Desired career (string)
- weekly_study_hours: Available weekly study time
  (integer between 1 and 168)

If required information is missing or invalid,
FastAPI returns HTTP 422 Validation Error.


### Get current student profile

**GET `/students/me`**

Requires authentication.

Returns the student profile associated with the current JWT-authenticated account.

The frontend does not need to know the student database ID.

If no student profile exists, the backend returns `404 Not Found`.

## 4. CV Upload and Analysis

### Upload a CV

**POST `/cv/upload`**

Requires authentication.

Content type: `multipart/form-data`

Use a form field named `file` containing a PDF or DOCX document.

The current backend accepts PDF and DOCX files, with a maximum supported file size of 5 MB.

A successful response includes an analysis ID, extracted CV text, and detected career-related information.

### Get saved CV analyses

**GET `/cv/analyses`**

Requires authentication.

Returns the authenticated user's saved CV analysis records.

## 5. Career Recommendations

### Rule-based recommendations

**GET `/careers/recommendations`**

Requires authentication.

Compares detected CV skills with predefined career requirements.

### Hybrid AI recommendations

**GET `/careers/ai-recommendations`**

Requires authentication.

Uses a hybrid model combining rule-based skill matching and semantic similarity.

The current prototype uses a 60% skill-matching component and a 40% AI-semantic component.

The response contains recommended careers, matching skills, missing skills, skill-match percentages, and hybrid scores.

Scores are recommendation-ranking measures, not probabilities of career success.

## 6. Personalized Learning Roadmaps

**GET `/careers/roadmap?career=Backend%20Developer`**

Requires authentication.

The `career` query parameter is required.

The backend identifies missing skills for the selected career and generates a learning plan using the student's weekly study hours.

The response includes learning topics, estimated hours, estimated weeks, and roadmap steps.

## 7. Frontend Connection

The current backend CORS configuration permits these frontend origins:

- `http://127.0.0.1:5500`
- `http://localhost:5500`

The frontend should use the FastAPI base URL `http://127.0.0.1:8002` during local development.

The frontend must send JWT bearer tokens to protected endpoints and handle expired tokens and API errors appropriately.

## 8. Recommended Integration Order

1. Connect registration and login.
2. Implement authenticated account and student-profile retrieval.
3. Connect student profile creation.
4. Integrate PDF/DOCX uploads.
5. Display AI career recommendations.
6. Display learning roadmaps.
7. Test the complete student workflow.
8. Verify errors, authentication, and data privacy.

## 9. Important Notes

- Never commit `.env` files, database passwords, or JWT secrets.
- Use local development credentials rather than shared production credentials.
- Avoid including JWT tokens in screenshots or logs.
- The backend and database must be running before the frontend can call the API.
- Consult Swagger for the authoritative request and response schemas.

## 10. Current Development Status

The backend currently implements the main student workflow.

The most recent complete backend test run reported 21 passing automated tests.

Frontend integration, broader security testing, and production deployment are still in progress.
