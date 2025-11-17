<?php
$title = 'Login';
ob_start();
?>

<div class="card" style="max-width: 500px; margin: 3rem auto;">
    <h2 style="margin-bottom: 1.5rem; text-align: center;">Login</h2>

    <form method="POST" action="/login">
        <div class="form-group">
            <label for="username">Username</label>
            <input type="text" id="username" name="username" required>
        </div>

        <div class="form-group">
            <label for="password">Password</label>
            <input type="password" id="password" name="password" required>
        </div>

        <button type="submit" style="width: 100%;">Login</button>
    </form>

    <p style="text-align: center; margin-top: 1.5rem;">
        Don't have an account? <a href="/register">Register here</a>
    </p>
</div>

<?php
$content = ob_get_clean();
require 'layout.php';
?>
