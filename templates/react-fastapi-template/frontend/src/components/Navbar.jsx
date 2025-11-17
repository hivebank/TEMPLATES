import { Link } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

export default function Navbar() {
  const { user, logout } = useAuth()

  return (
    <nav className="bg-white shadow-lg">
      <div className="max-w-7xl mx-auto px-4">
        <div className="flex justify-between h-16">
          <div className="flex space-x-7">
            <div className="flex items-center">
              <Link to="/" className="text-xl font-semibold text-gray-800">
                React FastAPI Template
              </Link>
            </div>
            {user && (
              <div className="hidden md:flex items-center space-x-1">
                <Link
                  to="/dashboard"
                  className="py-4 px-2 text-gray-700 hover:text-blue-500 transition duration-300"
                >
                  Dashboard
                </Link>
                <Link
                  to="/items"
                  className="py-4 px-2 text-gray-700 hover:text-blue-500 transition duration-300"
                >
                  Items
                </Link>
              </div>
            )}
          </div>
          <div className="flex items-center space-x-3">
            {user ? (
              <>
                <span className="text-gray-700">Hello, {user.username}</span>
                <button
                  onClick={logout}
                  className="py-2 px-4 font-medium text-white bg-red-500 rounded hover:bg-red-600 transition duration-300"
                >
                  Logout
                </button>
              </>
            ) : (
              <>
                <Link
                  to="/login"
                  className="py-2 px-4 font-medium text-gray-700 hover:text-blue-500 transition duration-300"
                >
                  Login
                </Link>
                <Link
                  to="/register"
                  className="py-2 px-4 font-medium text-white bg-blue-500 rounded hover:bg-blue-600 transition duration-300"
                >
                  Sign Up
                </Link>
              </>
            )}
          </div>
        </div>
      </div>
    </nav>
  )
}
