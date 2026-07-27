// ================================
// 🌐 API Configuration Constants
// ================================

// TEMPORARY PRODUCTION FIX
// ------------------------
// We are using Nginx as a reverse proxy.
// Frontend must NOT know backend host, IP, or port.
//
// Setting this to an empty string makes all calls like:
// fetch(`${LOCAL_API_URL}/api/...`)
// resolve to:
// fetch(`/api/...`)
//
// Nginx then forwards /api → backend (127.0.0.1:8000)

export const LOCAL_API_URL = "http://127.0.0.1:8000";

