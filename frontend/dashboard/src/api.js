import axios from 'axios'
const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

export async function fetchDashboard(farmId='farm-1') {
  const res = await axios.get(`${API_BASE}/api/v1/farms/${farmId}/dashboard`)
  return res.data
}
