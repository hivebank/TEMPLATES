<?php
$title = 'My Files';
ob_start();
?>

<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 2rem;">
    <h1>My Files</h1>
    <a href="/upload" class="btn">Upload New File</a>
</div>

<?php if (count($files) === 0): ?>
    <div class="card" style="text-align: center; padding: 3rem;">
        <p style="font-size: 1.2rem; color: #666;">No files uploaded yet</p>
        <a href="/upload" class="btn" style="margin-top: 1rem;">Upload Your First File</a>
    </div>
<?php else: ?>
    <div class="card">
        <table>
            <thead>
                <tr>
                    <th>Filename</th>
                    <th>Type</th>
                    <th>Size</th>
                    <th>Uploaded</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                <?php foreach ($files as $file): ?>
                <tr>
                    <td><?= htmlspecialchars($file['original_name']) ?></td>
                    <td><?= htmlspecialchars($file['mime_type']) ?></td>
                    <td><?= number_format($file['file_size'] / 1024, 2) ?> KB</td>
                    <td><?= date('M j, Y g:i A', strtotime($file['uploaded_at'])) ?></td>
                    <td>
                        <a href="/delete-file?id=<?= $file['id'] ?>"
                           class="btn btn-danger"
                           onclick="return confirm('Are you sure you want to delete this file?')"
                           style="padding: 0.5rem 1rem; font-size: 0.9rem;">
                            Delete
                        </a>
                    </td>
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
