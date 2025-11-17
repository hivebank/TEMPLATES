<?php

class HomeController {

    public function index() {
        require BASE_PATH . '/src/views/home.php';
    }

    public function dashboard() {
        if (!isset($_SESSION['user_id'])) {
            header('Location: /login');
            exit;
        }

        $user = User::findById($_SESSION['user_id']);
        $files = File::getByUserId($_SESSION['user_id']);

        require BASE_PATH . '/src/views/dashboard.php';
    }
}
