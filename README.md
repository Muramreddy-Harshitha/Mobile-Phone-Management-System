# 📱 Mobile Phone Management System
#  Description

The **Mobile Phone Management System** is a backend REST API application developed using Python and FastAPI. It manages mobile phone details such as brand, model, price, RAM, storage, and battery capacity.

The application uses Aiven PostgreSQL as a cloud database and Cloudinary for storing mobile phone images. It supports complete CRUD operations, including partial updates using PATCH.

The application is deployed on Render.

## 🚀 Technologies Used

- **Python** – Backend programming language
- **FastAPI** – Web framework for building REST APIs
- **Uvicorn** – ASGI server
- **PostgreSQL** – Relational database
- **Aiven** – Cloud PostgreSQL hosting
- **Cloudinary** – Image upload and storage
- **Render** – Application deployment
- **Git & GitHub** – Version control and source code management
- **Postman** – API testing

## ✨ Features

- Add new mobile phone details.
- View all available mobile phones.
- Retrieve mobile details using ID.
- Update complete mobile details using PUT.
- Update selected mobile details using PATCH.
- Delete mobile phone records.
- Upload mobile images using Cloudinary.
- Store mobile details and image URLs in PostgreSQL.
- Cloud-based deployment using Render.

## 📂 Project Structure

```text
Mobile_Phone_Management/
│
├── main.py
├── database.py
├── schemas.py
├── cloudinary_config.py
├── requirements.txt
├── .env
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd Mobile-Phone-Management-System
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## 🔐 Environment Variables

Create a `.env` file in the project root directory.

```env
DB_HOST=your_aiven_host
DB_PORT=your_aiven_port
DB_NAME=defaultdb
DB_USER=avnadmin
DB_PASSWORD=your_aiven_password
DB_SSLMODE=require

CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret
```

**Note:** Replace the values with your actual Aiven PostgreSQL and Cloudinary credentials.

Never upload your `.env` file to GitHub.

## ▶️ Run the Application

Start the FastAPI application using Uvicorn:

```bash
python -m uvicorn main:app --reload --port 9000
```

Application URL:

```text
http://127.0.0.1:9000
```

Swagger API Documentation:

```text
http://127.0.0.1:9000/docs
```

## 🔗 API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/mobiles` | Add a new mobile |
| GET | `/mobiles` | Retrieve all mobiles |
| GET | `/mobiles/{mobile_id}` | Retrieve mobile by ID |
| PUT | `/mobiles/{mobile_id}` | Update complete mobile details |
| PATCH | `/mobiles/{mobile_id}` | Update selected mobile fields |
| DELETE | `/mobiles/{mobile_id}` | Delete mobile by ID |

## 🧪 API Testing

All API endpoints can be tested using:

- Postman
- FastAPI Swagger UI

For adding and updating mobile details with images, use `multipart/form-data`.

For PATCH requests, use `Body → raw → JSON`.

Example PATCH request:

```json
{
    "price": 65000,
    "ram": "12GB"
}
```

## ☁️ Cloud Services

### Aiven PostgreSQL
Used to store mobile phone information, including brand, model, price, RAM, storage, battery, image URL, and Cloudinary public ID.

### Cloudinary
Used to upload and store mobile phone images. The secure image URL is saved in PostgreSQL.

### Render
Used to deploy the FastAPI backend application.

## 📦 Deployment

The application is deployed using Render.

Build Command:

```bash
pip install -r requirements.txt
```

Start Command:

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

Configure all required environment variables in the Render dashboard.

## 🎯 Learning Outcomes

- Understanding REST API development using FastAPI.
- Implementing CRUD operations.
- Connecting Python applications with PostgreSQL.
- Working with cloud databases using Aiven.
- Uploading and managing images using Cloudinary.
- Testing APIs using Postman and Swagger.
- Deploying backend applications using Render.
- Managing project code using Git and GitHub.

## 👩‍💻 Author

**Harshitha**

GitHub: [Your GitHub Profile](YOUR_GITHUB_PROFILE_URL)

## 📄 License

This project is developed for educational and learning purposes.
