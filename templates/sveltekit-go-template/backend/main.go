package main

import (
	"database/sql"
	"log"
	"os"
	"time"

	"github.com/gofiber/fiber/v2"
	"github.com/gofiber/fiber/v2/middleware/cors"
	"github.com/gofiber/fiber/v2/middleware/session"
	"github.com/google/uuid"
	_ "github.com/lib/pq"
	"golang.org/x/crypto/bcrypt"
)

var (
	db    *sql.DB
	store *session.Store
)

type User struct {
	ID        string    `json:"id"`
	Email     string    `json:"email"`
	Username  string    `json:"username"`
	Password  string    `json:"-"`
	Role      string    `json:"role"`
	CreatedAt time.Time `json:"created_at"`
}

type Product struct {
	ID          string    `json:"id"`
	Name        string    `json:"name"`
	Description string    `json:"description"`
	Price       float64   `json:"price"`
	UserID      string    `json:"user_id"`
	CreatedAt   time.Time `json:"created_at"`
	UpdatedAt   time.Time `json:"updated_at"`
}

type CreateUserRequest struct {
	Email    string `json:"email"`
	Username string `json:"username"`
	Password string `json:"password"`
}

type LoginRequest struct {
	Username string `json:"username"`
	Password string `json:"password"`
}

type ProductRequest struct {
	Name        string  `json:"name"`
	Description string  `json:"description"`
	Price       float64 `json:"price"`
}

func initDB() {
	var err error
	dbURL := os.Getenv("DATABASE_URL")
	if dbURL == "" {
		dbURL = "postgres://postgres:postgres@localhost/sveltekit_go?sslmode=disable"
	}

	db, err = sql.Open("postgres", dbURL)
	if err != nil {
		log.Fatal(err)
	}

	if err = db.Ping(); err != nil {
		log.Fatal(err)
	}

	// Create tables
	createTables := `
		CREATE TABLE IF NOT EXISTS users (
			id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
			email VARCHAR(255) UNIQUE NOT NULL,
			username VARCHAR(255) UNIQUE NOT NULL,
			password VARCHAR(255) NOT NULL,
			role VARCHAR(50) DEFAULT 'user',
			created_at TIMESTAMP DEFAULT NOW()
		);

		CREATE TABLE IF NOT EXISTS products (
			id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
			name VARCHAR(255) NOT NULL,
			description TEXT,
			price DECIMAL(10, 2) NOT NULL,
			user_id UUID REFERENCES users(id) ON DELETE CASCADE,
			created_at TIMESTAMP DEFAULT NOW(),
			updated_at TIMESTAMP DEFAULT NOW()
		);
	`

	if _, err = db.Exec(createTables); err != nil {
		log.Fatal(err)
	}

	log.Println("Database initialized successfully")
}

func hashPassword(password string) (string, error) {
	bytes, err := bcrypt.GenerateFromPassword([]byte(password), 14)
	return string(bytes), err
}

func checkPassword(password, hash string) bool {
	err := bcrypt.CompareHashAndPassword([]byte(hash), []byte(password))
	return err == nil
}

func authMiddleware(c *fiber.Ctx) error {
	sess, err := store.Get(c)
	if err != nil {
		return c.Status(fiber.StatusUnauthorized).JSON(fiber.Map{"error": "Unauthorized"})
	}

	userID := sess.Get("user_id")
	if userID == nil {
		return c.Status(fiber.StatusUnauthorized).JSON(fiber.Map{"error": "Unauthorized"})
	}

	c.Locals("user_id", userID)
	return c.Next()
}

func adminMiddleware(c *fiber.Ctx) error {
	sess, err := store.Get(c)
	if err != nil {
		return c.Status(fiber.StatusUnauthorized).JSON(fiber.Map{"error": "Unauthorized"})
	}

	role := sess.Get("role")
	if role != "admin" {
		return c.Status(fiber.StatusForbidden).JSON(fiber.Map{"error": "Admin access required"})
	}

	return c.Next()
}

func register(c *fiber.Ctx) error {
	req := new(CreateUserRequest)
	if err := c.BodyParser(req); err != nil {
		return c.Status(fiber.StatusBadRequest).JSON(fiber.Map{"error": "Invalid request"})
	}

	hashedPassword, err := hashPassword(req.Password)
	if err != nil {
		return c.Status(fiber.StatusInternalServerError).JSON(fiber.Map{"error": "Failed to hash password"})
	}

	var user User
	err = db.QueryRow(
		"INSERT INTO users (email, username, password, role) VALUES ($1, $2, $3, 'user') RETURNING id, email, username, role, created_at",
		req.Email, req.Username, hashedPassword,
	).Scan(&user.ID, &user.Email, &user.Username, &user.Role, &user.CreatedAt)

	if err != nil {
		return c.Status(fiber.StatusBadRequest).JSON(fiber.Map{"error": "User already exists"})
	}

	return c.Status(fiber.StatusCreated).JSON(user)
}

func login(c *fiber.Ctx) error {
	req := new(LoginRequest)
	if err := c.BodyParser(req); err != nil {
		return c.Status(fiber.StatusBadRequest).JSON(fiber.Map{"error": "Invalid request"})
	}

	var user User
	err := db.QueryRow(
		"SELECT id, email, username, password, role, created_at FROM users WHERE username = $1",
		req.Username,
	).Scan(&user.ID, &user.Email, &user.Username, &user.Password, &user.Role, &user.CreatedAt)

	if err != nil || !checkPassword(req.Password, user.Password) {
		return c.Status(fiber.StatusUnauthorized).JSON(fiber.Map{"error": "Invalid credentials"})
	}

	sess, err := store.Get(c)
	if err != nil {
		return c.Status(fiber.StatusInternalServerError).JSON(fiber.Map{"error": "Session error"})
	}

	sess.Set("user_id", user.ID)
	sess.Set("role", user.Role)
	if err := sess.Save(); err != nil {
		return c.Status(fiber.StatusInternalServerError).JSON(fiber.Map{"error": "Session save error"})
	}

	user.Password = ""
	return c.JSON(user)
}

func logout(c *fiber.Ctx) error {
	sess, err := store.Get(c)
	if err != nil {
		return c.Status(fiber.StatusInternalServerError).JSON(fiber.Map{"error": "Session error"})
	}

	if err := sess.Destroy(); err != nil {
		return c.Status(fiber.StatusInternalServerError).JSON(fiber.Map{"error": "Logout failed"})
	}

	return c.JSON(fiber.Map{"message": "Logged out successfully"})
}

func getMe(c *fiber.Ctx) error {
	userID := c.Locals("user_id").(string)

	var user User
	err := db.QueryRow(
		"SELECT id, email, username, role, created_at FROM users WHERE id = $1",
		userID,
	).Scan(&user.ID, &user.Email, &user.Username, &user.Role, &user.CreatedAt)

	if err != nil {
		return c.Status(fiber.StatusNotFound).JSON(fiber.Map{"error": "User not found"})
	}

	return c.JSON(user)
}

func getUsers(c *fiber.Ctx) error {
	rows, err := db.Query("SELECT id, email, username, role, created_at FROM users")
	if err != nil {
		return c.Status(fiber.StatusInternalServerError).JSON(fiber.Map{"error": "Database error"})
	}
	defer rows.Close()

	users := []User{}
	for rows.Next() {
		var user User
		if err := rows.Scan(&user.ID, &user.Email, &user.Username, &user.Role, &user.CreatedAt); err != nil {
			continue
		}
		users = append(users, user)
	}

	return c.JSON(users)
}

func createProduct(c *fiber.Ctx) error {
	userID := c.Locals("user_id").(string)
	req := new(ProductRequest)
	if err := c.BodyParser(req); err != nil {
		return c.Status(fiber.StatusBadRequest).JSON(fiber.Map{"error": "Invalid request"})
	}

	var product Product
	err := db.QueryRow(
		"INSERT INTO products (name, description, price, user_id) VALUES ($1, $2, $3, $4) RETURNING id, name, description, price, user_id, created_at, updated_at",
		req.Name, req.Description, req.Price, userID,
	).Scan(&product.ID, &product.Name, &product.Description, &product.Price, &product.UserID, &product.CreatedAt, &product.UpdatedAt)

	if err != nil {
		return c.Status(fiber.StatusInternalServerError).JSON(fiber.Map{"error": "Failed to create product"})
	}

	return c.Status(fiber.StatusCreated).JSON(product)
}

func getProducts(c *fiber.Ctx) error {
	rows, err := db.Query("SELECT id, name, description, price, user_id, created_at, updated_at FROM products ORDER BY created_at DESC")
	if err != nil {
		return c.Status(fiber.StatusInternalServerError).JSON(fiber.Map{"error": "Database error"})
	}
	defer rows.Close()

	products := []Product{}
	for rows.Next() {
		var product Product
		if err := rows.Scan(&product.ID, &product.Name, &product.Description, &product.Price, &product.UserID, &product.CreatedAt, &product.UpdatedAt); err != nil {
			continue
		}
		products = append(products, product)
	}

	return c.JSON(products)
}

func updateProduct(c *fiber.Ctx) error {
	productID := c.Params("id")
	userID := c.Locals("user_id").(string)

	req := new(ProductRequest)
	if err := c.BodyParser(req); err != nil {
		return c.Status(fiber.StatusBadRequest).JSON(fiber.Map{"error": "Invalid request"})
	}

	var product Product
	err := db.QueryRow(
		"UPDATE products SET name = $1, description = $2, price = $3, updated_at = NOW() WHERE id = $4 AND user_id = $5 RETURNING id, name, description, price, user_id, created_at, updated_at",
		req.Name, req.Description, req.Price, productID, userID,
	).Scan(&product.ID, &product.Name, &product.Description, &product.Price, &product.UserID, &product.CreatedAt, &product.UpdatedAt)

	if err != nil {
		return c.Status(fiber.StatusNotFound).JSON(fiber.Map{"error": "Product not found or unauthorized"})
	}

	return c.JSON(product)
}

func deleteProduct(c *fiber.Ctx) error {
	productID := c.Params("id")
	userID := c.Locals("user_id").(string)

	result, err := db.Exec("DELETE FROM products WHERE id = $1 AND user_id = $2", productID, userID)
	if err != nil {
		return c.Status(fiber.StatusInternalServerError).JSON(fiber.Map{"error": "Failed to delete product"})
	}

	rowsAffected, _ := result.RowsAffected()
	if rowsAffected == 0 {
		return c.Status(fiber.StatusNotFound).JSON(fiber.Map{"error": "Product not found or unauthorized"})
	}

	return c.SendStatus(fiber.StatusNoContent)
}

func main() {
	initDB()
	defer db.Close()

	store = session.New()

	app := fiber.New()

	app.Use(cors.New(cors.Config{
		AllowOrigins:     "http://localhost:5173",
		AllowCredentials: true,
	}))

	// Public routes
	app.Get("/", func(c *fiber.Ctx) error {
		return c.JSON(fiber.Map{"message": "SvelteKit Go Template API", "version": "1.0.0"})
	})
	app.Post("/api/register", register)
	app.Post("/api/login", login)

	// Protected routes
	api := app.Group("/api", authMiddleware)
	api.Post("/logout", logout)
	api.Get("/me", getMe)
	api.Get("/products", getProducts)
	api.Post("/products", createProduct)
	api.Put("/products/:id", updateProduct)
	api.Delete("/products/:id", deleteProduct)

	// Admin routes
	admin := api.Group("/admin", adminMiddleware)
	admin.Get("/users", getUsers)

	port := os.Getenv("PORT")
	if port == "" {
		port = "8000"
	}

	log.Printf("Server starting on port %s", port)
	log.Fatal(app.Listen(":" + port))
}
