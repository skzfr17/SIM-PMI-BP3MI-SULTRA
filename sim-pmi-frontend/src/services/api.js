import axios from 'axios'

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000/api/',
})

// Mengirim token secara otomatis pada setiap permintaan API
// Mengirim token hanya pada endpoint yang membutuhkan autentikasi
api.interceptors.request.use((config) => {
  const endpointPublik = [
  'berita/',
  'smk-go-global/pelatihan/',
  'pmi/statistik/',
  'pmi/tahun/',
  'pmi/informasi/',
]

  const isEndpointPublik = endpointPublik.some(endpoint =>
    config.url?.startsWith(endpoint)
  )

  if (isEndpointPublik) {
    delete config.headers.Authorization
    return config
  }

  const token = sessionStorage.getItem('token')

  if (token) {
    config.headers.Authorization = `Token ${token}`
  }

  return config
})

export default api