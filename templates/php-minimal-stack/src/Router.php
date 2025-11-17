<?php

class Router {
    private $routes = [];

    public function get($path, $handler) {
        $this->routes['GET'][$path] = $handler;
    }

    public function post($path, $handler) {
        $this->routes['POST'][$path] = $handler;
    }

    public function dispatch() {
        $method = $_SERVER['REQUEST_METHOD'];
        $path = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);

        // Remove trailing slash except for root
        if ($path !== '/' && substr($path, -1) === '/') {
            $path = rtrim($path, '/');
        }

        if (isset($this->routes[$method][$path])) {
            $this->callHandler($this->routes[$method][$path]);
        } else {
            http_response_code(404);
            echo "404 - Page Not Found";
        }
    }

    private function callHandler($handler) {
        list($controller, $method) = explode('@', $handler);
        $controllerInstance = new $controller();
        $controllerInstance->$method();
    }
}
