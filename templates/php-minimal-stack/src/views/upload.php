<?php
$title = 'Upload File';
ob_start();
?>

<h1 style="margin-bottom: 2rem;">Upload File</h1>

<div class="card" style="max-width: 600px; margin: 0 auto;">
    <form method="POST" action="/upload" enctype="multipart/form-data">
        <div class="form-group">
            <label for="file">Choose File</label>
            <input type="file" id="file" name="file" required>
            <p style="margin-top: 0.5rem; font-size: 0.9rem; color: #666;">
                Allowed types: JPEG, PNG, GIF, PDF, TXT<br>
                Maximum size: 5MB
            </p>
        </div>

        <button type="submit" style="width: 100%;">Upload File</button>
    </form>

    <div style="margin-top: 2rem; text-align: center;">
        <a href="/files">View all files</a>
    </div>
</div>

<?php
$content = ob_get_clean();
require 'layout.php';
?>
