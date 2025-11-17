<?php
$title = 'Dashboard';
ob_start();
?>

<h1 style="margin-bottom: 2rem;">Dashboard</h1>

<div class="card">
    <h2>Welcome, <?= htmlspecialchars($user['username']) ?>!</h2>
    <p style="margin-top: 1rem; color: #666;">
        Email: <?= htmlspecialchars($user['email']) ?>
    </p>
    <p style="color: #666;">
        Member since: <?= date('F j, Y', strtotime($user['created_at'])) ?>
    </p>
</div>

<div class="card">
    <h3 style="margin-bottom: 1rem;">Quick Stats</h3>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem;">
        <div style="background: #ecf0f1; padding: 1.5rem; border-radius: 4px;">
            <h4 style="color: #7f8c8d;">Total Files</h4>
            <p style="font-size: 2rem; font-weight: bold; color: #34495e;"><?= count($files) ?></p>
        </div>
        <div style="background: #ecf0f1; padding: 1.5rem; border-radius: 4px;">
            <h4 style="color: #7f8c8d;">Total Size</h4>
            <p style="font-size: 2rem; font-weight: bold; color: #34495e;">
                <?= number_format(array_sum(array_column($files, 'file_size')) / 1024 / 1024, 2) ?> MB
            </p>
        </div>
    </div>
</div>

<div class="card">
    <h3 style="margin-bottom: 1rem;">Quick Actions</h3>
    <div style="display: flex; gap: 1rem;">
        <a href="/upload" class="btn">Upload File</a>
        <a href="/files" class="btn" style="background: #2ecc71;">View Files</a>
    </div>
</div>

<?php if (count($files) > 0): ?>
<div class="card">
    <h3 style="margin-bottom: 1rem;">Recent Files</h3>
    <table>
        <thead>
            <tr>
                <th>Filename</th>
                <th>Size</th>
                <th>Uploaded</th>
            </tr>
        </thead>
        <tbody>
            <?php foreach (array_slice($files, 0, 5) as $file): ?>
            <tr>
                <td><?= htmlspecialchars($file['original_name']) ?></td>
                <td><?= number_format($file['file_size'] / 1024, 2) ?> KB</td>
                <td><?= date('M j, Y g:i A', strtotime($file['uploaded_at'])) ?></td>
            </tr>
            <?php endforeach; ?>
        </tbody>
    </table>
</div>
<?php endif; ?>

<?php
$content = ob_get_clean();
require 'layout.php';
?>
