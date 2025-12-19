<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Simple Shopping Web App - Django</title>
    <style>
        body {
            font-family: Arial, Helvetica, sans-serif;
            background: #0f0f14;
            color: #eaeaea;
            line-height: 1.6;
            padding: 30px;
        }
        h1, h2, h3 {
            color: #6cf3ff;
        }
        code {
            background: #1b1b24;
            padding: 4px 8px;
            border-radius: 4px;
            color: #9effc1;
        }
        ul {
            margin-left: 20px;
        }
        a {
            color: #9bdcff;
            text-decoration: none;
        }
        .box {
            background: #161622;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 25px;
        }
    </style>
</head>
<body>

<h1>🛒 Simple Shopping Web Application</h1>

<div class="box">
    <p>
        This is a small shopping web application built using <strong>Django</strong> as the backend
        and <strong>HTML, CSS, and JavaScript</strong> for the frontend.
        The project is designed mainly for <strong>learning, demos, and small project expos</strong>.
    </p>
    <p>
        It is <strong>not intended for final production use</strong>, but it clearly demonstrates
        how an e-commerce-style system works using Django.
    </p>
</div>

<h2>✨ Features</h2>
<div class="box">
    <ul>
        <li>User Login and Signup</li>
        <li>Admin Panel (Django default admin)</li>
        <li>Add, edit, delete products from admin</li>
        <li>Product images, price management</li>
        <li>Add to Cart functionality</li>
        <li>Neon and white themed UI</li>
        <li>User data stored in SQLite3 (local database)</li>
    </ul>
</div>

<h2>⚠️ Known Limitations</h2>
<div class="box">
    <ul>
        <li>Password reset feature exists but needs additional work to function correctly</li>
        <li>Buy / checkout page needs improvement</li>
        <li>UI can be smoother and more polished</li>
        <li>Not optimized for large-scale or production environments</li>
    </ul>
</div>

<h2>🎯 Project Purpose</h2>
<div class="box">
    <p>
        This project is suitable for:
    </p>
    <ul>
        <li>Django beginners</li>
        <li>College mini-projects</li>
        <li>Live demos and project expos</li>
        <li>Learning backend + frontend integration</li>
    </ul>
</div>

<h2>📦 Tech Stack</h2>
<div class="box">
    <ul>
        <li><strong>Backend:</strong> Django (Python)</li>
        <li><strong>Frontend:</strong> HTML, CSS, JavaScript</li>
        <li><strong>Database:</strong> SQLite3</li>
    </ul>
</div>

<h2>📥 Clone the Repository</h2>
<div class="box">
    <code>git clone https://github.com/daemonunit42/simple-shooping.git</code>
</div>

<h2>▶️ Run the Project</h2>
<div class="box">
    <ol>
        <li>Navigate to the project folder:
            <br><code>cd simple-shooping</code>
        </li>
        <li>Install Django (if not installed):
            <br><code>pip install django</code>
        </li>
        <li>Run database migrations:
            <br><code>python manage.py makemigrations</code><br>
            <code>python manage.py migrate</code>
        </li>
        <li>Create admin user (optional):
            <br><code>python manage.py createsuperuser</code>
        </li>
        <li>Start the server:
            <br><code>python manage.py runserver</code>
        </li>
        <li>Open in browser:
            <br><code>http://127.0.0.1:8000/</code>
        </li>
    </ol>
</div>

<h2>🔐 Admin Panel</h2>
<div class="box">
    <p>
        Admin dashboard is available at:
    </p>
    <code>http://127.0.0.1:8000/admin/</code>
    <p>
        From the admin panel, products can be added, edited, deleted,
        including images and pricing.
    </p>
</div>

<h2>📌 Final Note</h2>
<div class="box">
    <p>
        This project is built for learning purposes and demonstrations.
        It helps beginners understand how Django works with frontend technologies
        in a real-world-style application.
    </p>
</div>

</body>
</html>
