<?php
// Minimal PHP MVC Framework Entry Point
session_start();

define('BASE_PATH', dirname(__DIR__));
define('UPLOAD_PATH', BASE_PATH . '/uploads');

require_once BASE_PATH . '/src/Database.php';
require_once BASE_PATH . '/src/Router.php';
require_once BASE_PATH . '/src/controllers/AuthController.php';
require_once BASE_PATH . '/src/controllers/HomeController.php';
require_once BASE_PATH . '/src/controllers/FileController.php';
require_once BASE_PATH . '/src/models/User.php';
require_once BASE_PATH . '/src/models/File.php';

// Initialize database
$db = new Database();
$db->initialize();

// Initialize router
$router = new Router();

// Define routes
$router->get('/', 'HomeController@index');
$router->get('/login', 'AuthController@showLogin');
$router->post('/login', 'AuthController@login');
$router->get('/register', 'AuthController@showRegister');
$router->post('/register', 'AuthController@register');
$router->get('/logout', 'AuthController@logout');
$router->get('/dashboard', 'HomeController@dashboard');
$router->get('/upload', 'FileController@showUpload');
$router->post('/upload', 'FileController@upload');
$router->get('/files', 'FileController@list');
$router->get('/delete-file', 'FileController@delete');

// Dispatch request
$router->dispatch();
