import { useAuth } from '../context/AuthContext'

export default function Dashboard() {
  const { user } = useAuth()

  return (
    <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
      <div className="px-4 py-6 sm:px-0">
        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="px-4 py-5 sm:p-6">
            <h1 className="text-3xl font-bold text-gray-900 mb-4">Welcome to Dashboard</h1>
            <div className="mt-4">
              <dl className="grid grid-cols-1 gap-5 sm:grid-cols-2">
                <div className="px-4 py-5 bg-gray-50 shadow rounded-lg overflow-hidden sm:p-6">
                  <dt className="text-sm font-medium text-gray-500 truncate">Email</dt>
                  <dd className="mt-1 text-lg font-semibold text-gray-900">{user?.email}</dd>
                </div>
                <div className="px-4 py-5 bg-gray-50 shadow rounded-lg overflow-hidden sm:p-6">
                  <dt className="text-sm font-medium text-gray-500 truncate">Username</dt>
                  <dd className="mt-1 text-lg font-semibold text-gray-900">{user?.username}</dd>
                </div>
              </dl>
            </div>
            <div className="mt-6">
              <h2 className="text-xl font-semibold text-gray-900 mb-2">Getting Started</h2>
              <ul className="list-disc list-inside space-y-2 text-gray-700">
                <li>Navigate to Items to manage your CRUD operations</li>
                <li>Your session is secured with JWT authentication</li>
                <li>Explore the API documentation at <code className="bg-gray-100 px-2 py-1 rounded">http://localhost:8000/docs</code></li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
