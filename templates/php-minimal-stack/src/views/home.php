<?php
$title = 'Home';
ob_start();
?>

<div class="card" style="text-align: center; margin-top: 3rem;">
    <h1 style="font-size: 2.5rem; margin-bottom: 1rem;">Welcome to PHP Minimal Stack</h1>
    <p style="font-size: 1.2rem; color: #666; margin-bottom: 2rem;">
        A ultra-minimal MVC framework built with pure PHP 8.3
    </p>
    <div style="display: flex; gap: 1rem; justify-content: center;">
        <a href="/login" class="btn">Login</a>
        <a href="/register" class="btn" style="background: #2ecc71;">Register</a>
    </div>

    <div style="margin-top: 3rem; text-align: left;">
        <h2 style="margin-bottom: 1rem;">Features:</h2>
        <ul style="list-style-position: inside; line-height: 2;">
            <li>Pure PHP 8.3 - No frameworks required</li>
            <li>Minimal MVC architecture</li>
            <li>SQLite database</li>
            <li>User authentication (login/register)</li>
            <li>File upload system with validation</li>
            <li>Clean routing system</li>
            <li>Session management</li>
        </ul>
    </div>
</div>

<?php
$content = ob_get_clean();
require 'layout.php';
?>
