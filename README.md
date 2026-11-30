# FastAPI Social App

A full-stack social media application built with **FastAPI** and **Streamlit**, featuring user authentication, JWT authorization, image uploads, and a social feed.

## 🚀 Live Demo

- **Live Application:** [Open FastAPI Social App](https://fastapi-social-app-qeau.onrender.com)
- **API Documentation:** [Explore Swagger UI](https://fastapi-social-app-qeau.onrender.com/api/docs)
- **OpenAPI Schema:** [View API Schema](https://fastapi-social-app-qeau.onrender.com/api/openapi.json)

## ✨ Features

- User registration and login
- JWT-based authentication
- Secure password handling
- User profile management
- Image and file uploads
- Social media feed
- Post deletion
- RESTful API endpoints
- Interactive API documentation

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| Streamlit | Frontend interface |
| JWT | Authentication |
| Docker | Application containerization |
| Nginx | Reverse proxy |
| Render | Cloud deployment |

## 📁 Project Structure

```text
FastAPI_PP/
│
├── app/
│   └── app.py
│
├── src/
│   └── ...
│
├── Dockerfile
├── nginx.conf.template
├── start.sh
├── pyproject.toml
├── uv.lock
└── README.md
```

## ⚙️ Run Locally

1. Clone the repository:

```bash
git clone https://github.com/Pooja-mohite/fastapi-social-app.git
```

2. Navigate to the project directory:

```bash
cd fastapi-social-app
```

3. Install dependencies using uv:

```bash
uv sync
```

4. Configure the required environment variables.

5. Start the application using the project's configured startup commands.

## 🔐 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/jwt/register` | Register user |
| POST | `/auth/jwt/login` | User login |
| POST | `/auth/jwt/logout` | User logout |
| GET | `/users/jwt/me` | Get current user |
| PATCH | `/users/jwt/me` | Update profile |
| POST | `/upload` | Upload file |
| GET | `/feed` | Retrieve social feed |
| DELETE | `/posts/{post_id}` | Delete post |

## ☁️ Deployment

The application is deployed on Render using Docker.

- Frontend: Streamlit
- Backend: FastAPI with Uvicorn
- Reverse Proxy: Nginx

## 👩‍💻 Author

**Pooja Mohite**

[GitHub Profile](https://github.com/Pooja-mohite)

---

*Built as a hands-on project to learn backend development, REST APIs, authentication, and cloud deployment.*
