<?php

require_once __DIR__ . '/../src/Database.php';

define('BASE_PATH', dirname(__DIR__));

class DatabaseTest {
    public function testConnection() {
        try {
            $db = Database::getInstance();
            $conn = $db->getConnection();

            if ($conn) {
                echo "✓ Database connection successful\n";
                return true;
            }
        } catch (Exception $e) {
            echo "✗ Database connection failed: " . $e->getMessage() . "\n";
            return false;
        }
    }

    public function testTableCreation() {
        try {
            $db = Database::getInstance();
            $db->initialize();

            $conn = $db->getConnection();
            $stmt = $conn->query("SELECT name FROM sqlite_master WHERE type='table'");
            $tables = $stmt->fetchAll(PDO::FETCH_COLUMN);

            if (in_array('users', $tables) && in_array('files', $tables)) {
                echo "✓ Tables created successfully\n";
                return true;
            } else {
                echo "✗ Table creation failed\n";
                return false;
            }
        } catch (Exception $e) {
            echo "✗ Table creation failed: " . $e->getMessage() . "\n";
            return false;
        }
    }

    public function runAll() {
        echo "Running tests...\n\n";
        $this->testConnection();
        $this->testTableCreation();
        echo "\nTests completed!\n";
    }
}

if (php_sapi_name() === 'cli') {
    $test = new DatabaseTest();
    $test->runAll();
}
