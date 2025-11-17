<?php
$title = 'Register';
ob_start();
?>

<div class="card" style="max-width: 500px; margin: 3rem auto;">
    <h2 style="margin-bottom: 1.5rem; text-align: center;">Register</h2>

    <form method="POST" action="/register">
        <div class="form-group">
            <label for="username">Username</label>
            <input type="text" id="username" name="username" required>
        </div>

        <div class="form-group">
            <label for="email">Email</label>
            <input type="email" id="email" name="email" required>
        </div>

        <div class="form-group">
            <label for="password">Password</label>
            <input type="password" id="password" name="password" required minlength="6">
        </div>

        <div class="form-group">
            <label for="confirm_password">Confirm Password</label>
            <input type="password" id="confirm_password" name="confirm_password" required minlength="6">
        </div>

        <button type="submit" style="width: 100%;">Register</button>
    </form>

    <p style="text-align: center; margin-top: 1.5rem;">
        Already have an account? <a href="/login">Login here</a>
    </p>
</div>

<?php
$content = ob_get_clean();
require 'layout.php';
?>
