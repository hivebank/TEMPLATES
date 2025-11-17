<?php

class File {

    public static function create($userId, $filename, $originalName, $fileSize, $mimeType) {
        $db = Database::getInstance()->getConnection();
        $stmt = $db->prepare("INSERT INTO files (user_id, filename, original_name, file_size, mime_type) VALUES (?, ?, ?, ?, ?)");
        $stmt->execute([$userId, $filename, $originalName, $fileSize, $mimeType]);
        return $db->lastInsertId();
    }

    public static function getByUserId($userId) {
        $db = Database::getInstance()->getConnection();
        $stmt = $db->prepare("SELECT * FROM files WHERE user_id = ? ORDER BY uploaded_at DESC");
        $stmt->execute([$userId]);
        return $stmt->fetchAll(PDO::FETCH_ASSOC);
    }

    public static function findById($id) {
        $db = Database::getInstance()->getConnection();
        $stmt = $db->prepare("SELECT * FROM files WHERE id = ?");
        $stmt->execute([$id]);
        return $stmt->fetch(PDO::FETCH_ASSOC);
    }

    public static function delete($id) {
        $db = Database::getInstance()->getConnection();
        $stmt = $db->prepare("DELETE FROM files WHERE id = ?");
        $stmt->execute([$id]);
    }
}
