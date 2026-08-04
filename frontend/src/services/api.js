import axios from 'axios'

const baseURL = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api'
//const env = import.meta.env.ENV
//const baseURL = env === 'dev' ? 'http://127.0.0.1:8000/api':'https://pycamp.pythonanywhere.com/api'

const api = axios.create({
  baseURL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export default api
