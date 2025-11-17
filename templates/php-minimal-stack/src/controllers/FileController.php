<?php

class FileController {

    public function showUpload() {
        if (!isset($_SESSION['user_id'])) {
            header('Location: /login');
            exit;
        }
        require BASE_PATH . '/src/views/upload.php';
    }

    public function upload() {
        if (!isset($_SESSION['user_id'])) {
            header('Location: /login');
            exit;
        }

        if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
            header('Location: /upload');
            exit;
        }

        if (!isset($_FILES['file']) || $_FILES['file']['error'] !== UPLOAD_ERR_OK) {
            $_SESSION['error'] = 'File upload failed';
            header('Location: /upload');
            exit;
        }

        $file = $_FILES['file'];
        $allowedTypes = ['image/jpeg', 'image/png', 'image/gif', 'application/pdf', 'text/plain'];
        $maxSize = 5 * 1024 * 1024; // 5MB

        if (!in_array($file['type'], $allowedTypes)) {
            $_SESSION['error'] = 'File type not allowed';
            header('Location: /upload');
            exit;
        }

        if ($file['size'] > $maxSize) {
            $_SESSION['error'] = 'File size exceeds 5MB limit';
            header('Location: /upload');
            exit;
        }

        // Create uploads directory if it doesn't exist
        if (!is_dir(UPLOAD_PATH)) {
            mkdir(UPLOAD_PATH, 0755, true);
        }

        // Generate unique filename
        $extension = pathinfo($file['name'], PATHINFO_EXTENSION);
        $filename = uniqid() . '_' . time() . '.' . $extension;
        $filepath = UPLOAD_PATH . '/' . $filename;

        if (move_uploaded_file($file['tmp_name'], $filepath)) {
            File::create(
                $_SESSION['user_id'],
                $filename,
                $file['name'],
                $file['size'],
                $file['type']
            );
            $_SESSION['success'] = 'File uploaded successfully';
        } else {
            $_SESSION['error'] = 'Failed to save file';
        }

        header('Location: /files');
        exit;
    }

    public function list() {
        if (!isset($_SESSION['user_id'])) {
            header('Location: /login');
            exit;
        }

        $files = File::getByUserId($_SESSION['user_id']);
        require BASE_PATH . '/src/views/files.php';
    }

    public function delete() {
        if (!isset($_SESSION['user_id'])) {
            header('Location: /login');
            exit;
        }

        $fileId = $_GET['id'] ?? null;
        if ($fileId) {
            $file = File::findById($fileId);
            if ($file && $file['user_id'] == $_SESSION['user_id']) {
                // Delete physical file
                $filepath = UPLOAD_PATH . '/' . $file['filename'];
                if (file_exists($filepath)) {
                    unlink($filepath);
                }
                // Delete database record
                File::delete($fileId);
                $_SESSION['success'] = 'File deleted successfully';
            }
        }

        header('Location: /files');
        exit;
    }
}
