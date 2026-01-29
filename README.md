# Smart Comments App

A minimal, production-ready **Smart Comments** system built with **Django + React (TypeScript)**.

This project demonstrates how comment classification can enhance moderation workflows by automatically flagging comments that require review, while keeping the system simple, scalable, and easy to evolve.

---

## ✨ Features

### Backend (Django)
- Blog posts with comments
- Comment classification on creation (`safe` vs `needs_review`)
- Automatic flagging of comments that require moderation
- Clean service-layer architecture
- RESTful API using Django REST Framework

### Frontend (React + TypeScript)
- List posts
- View post details with comments
- Add new comments
- Visually highlight flagged comments
- Simple, readable UI focused on clarity

---

## 🧱 Architecture Overview

This project is structured as a **monorepo** to simplify review and iteration:

smart-comments/
├── backend/ # Django API
├── frontend/ # React + TypeScript UI
├── README.md
└── .gitignore


### Why a Monorepo?
- Single clone and setup for reviewers
- Easier to reason about end-to-end behavior
- Matches how small, fast-moving product teams typically work

---

## 🔙 Backend Architecture

### Domain Models
- **Post**: title, body, created_at
- **Comment**: text, author, post, created_at, flagged

### Classification Design
Classification is implemented as a **dedicated service layer**, not inside models or views.

blog/
└── services/
├── classifier.py
└── comment_service.py


This allows:
- Easy replacement of rule-based logic with an LLM or external service
- Independent unit testing
- Thin, readable views

### API Endpoints

| Method | Endpoint                         | Description |
|------|----------------------------------|-------------|
| GET  | `/api/posts/`                    | List posts |
| GET  | `/api/posts/{id}/`               | Retrieve post with comments |
| POST | `/api/posts/{id}/comments/`      | Add a comment (auto-classified) |

---

## 🎨 Frontend Architecture

The frontend is intentionally simple and explicit:
- No global state libraries
- Local state with clear data flow
- API access centralized in a small client layer

### Key Design Choices
- Explicit TypeScript interfaces for API contracts
- Clear loading and error states
- Highlighting of flagged comments for moderator visibility

---

## 🤖 Classification Logic

For this exercise, classification is **rule-based**:

- Comments containing keywords such as `spam`, `scam`, `fraud`, `hate`, or `abuse` are flagged
- All other comments are considered safe

### Why Rule-Based?
- Fast to implement
- Deterministic and easy to reason about
- Serves as a clean placeholder for future ML/LLM integration

The architecture allows seamless replacement with:
- OpenAI / Hugging Face models
- An internal ML service
- Async background classification jobs

---

## 🚀 Running the Project Locally

### Prerequisites
- Python 3.13+
- Node.js 20+
- pnpm
- pip + venv

---

### Backend Setup

```bash
cd backend
python3.13 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Backend runs at:
http://localhost:8000

### Frontend Setup

```bash
cd frontend
pnpm install
pnpm dev
```

Create a .env file in frontend/:

VITE_API_BASE_URL=http://localhost:8000/api

Backend runs at:
http://localhost:5173
