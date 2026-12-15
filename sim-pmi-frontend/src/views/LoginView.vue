<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '../services/api'

const router = useRouter()

const username = ref('')
const password = ref('')
const loading = ref(false)
const errorMessage = ref('')

const handleLogin = async () => {
  errorMessage.value = ''
  loading.value = true

  try {
    const response = await api.post('login/', {
      username: username.value,
      password: password.value,
    })

    const data = response.data

    // Menyimpan informasi login
    sessionStorage.setItem('token', data.token)
    sessionStorage.setItem('username', data.username)
    sessionStorage.setItem('roles', JSON.stringify(data.roles))

    // Mengarahkan pengguna ke Dashboard
    router.push('/dashboard')

  } catch (error) {
    errorMessage.value =
      error.response?.data?.message ||
      'Login gagal. Periksa koneksi atau akun Anda.'
  } finally {
    loading.value = false
  }
}
</script>


<template>
  <div class="login-container">
    <div class="login-card">

      <!-- Logo BP3MI -->
      <div class="logo-wrapper">
        <img
          src="/image/logo-bp3mi.svg"
          alt="Logo BP3MI Sulawesi Tenggara"
          class="logo"
        />
      </div>

      <!-- Identitas Sistem -->
      <div class="header">
        <h1>SIM PMI</h1>
        <h2>BP3MI Sulawesi Tenggara</h2>
        <p class="subtitle">
          Sistem Informasi Pekerja Migran Indonesia
        </p>
      </div>

      <div class="divider"></div>

      <p class="login-instruction">
        Silakan masuk untuk mengakses sistem
      </p>

      <form @submit.prevent="handleLogin">

        <div class="form-group">
          <label>Username</label>
          <input
            v-model="username"
            type="text"
            placeholder="Masukkan username"
            required
          />
        </div>

        <div class="form-group">
          <label>Password</label>
          <input
            v-model="password"
            type="password"
            placeholder="Masukkan password"
            required
          />
        </div>

        <p v-if="errorMessage" class="error-message">
          {{ errorMessage }}
        </p>

        <button type="submit" :disabled="loading">
          {{ loading ? 'Memproses...' : 'Masuk ke Sistem' }}
        </button>

      </form>

      <p class="footer-text">
        BP3MI Sulawesi Tenggara
      </p>

    </div>
  </div>
</template>

<style scoped>
.login-container {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: #F5F0E6;
  padding: 24px;
  box-sizing: border-box;
}

.login-card {
  width: 100%;
  max-width: 420px;
  background: #FFFEFA;
  padding: 38px 36px 28px;
  border-radius: 16px;
  border: 1px solid #E9DFCD;
  border-top: 5px solid #D6A638;
  box-shadow: 0 12px 35px rgba(30, 45, 65, 0.10);
  box-sizing: border-box;
}

/* Logo */
.logo-wrapper {
  display: flex;
  justify-content: center;
  margin-bottom: 18px;
}

.logo {
  width: 90px;
  height: 90px;
  object-fit: contain;
}

/* Header */
.header {
  text-align: center;
}

h1 {
  color: #17324F;
  font-size: 29px;
  font-weight: 800;
  letter-spacing: 1px;
  margin: 0 0 5px;
}

h2 {
  color: #263F59;
  font-size: 17px;
  font-weight: 700;
  margin: 0;
}

.subtitle {
  color: #8A806F;
  font-size: 13px;
  margin-top: 9px;
  line-height: 1.5;
}

.divider {
  height: 1px;
  background: #E9DFCD;
  margin: 25px 0 22px;
}

.login-instruction {
  color: #64748B;
  font-size: 14px;
  text-align: center;
  margin-bottom: 25px;
}

/* Form */
.form-group {
  margin-bottom: 19px;
}

label {
  display: block;
  margin-bottom: 8px;
  color: #263F59;
  font-size: 14px;
  font-weight: 600;
}

input {
  width: 100%;
  padding: 13px 14px;
  border: 1px solid #DDD5C7;
  border-radius: 8px;
  background: #FFFEFA;
  color: #263F59;
  font-size: 14px;
  box-sizing: border-box;
  outline: none;
  transition: border-color 0.2s, box-shadow 0.2s;
}

input::placeholder {
  color: #AAA395;
}

input:focus {
  border-color: #17324F;
  box-shadow: 0 0 0 3px rgba(23, 50, 79, 0.08);
}

/* Button */
button {
  width: 100%;
  padding: 13px;
  margin-top: 5px;
  background: #17324F;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 15px;
  font-weight: 700;
  transition: background 0.2s, transform 0.2s;
}

button:hover:not(:disabled) {
  background: #244967;
  transform: translateY(-1px);
}

button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* Error */
.error-message {
  color: #DC2626;
  background: #FEF2F2;
  border: 1px solid #FECACA;
  border-radius: 7px;
  padding: 10px 12px;
  font-size: 13px;
  margin-bottom: 15px;
}

/* Footer */
.footer-text {
  color: #A39A8B;
  font-size: 12px;
  text-align: center;
  margin: 25px 0 0;
}

@media (max-width: 480px) {
  .login-card {
    padding: 30px 23px 25px;
  }

  .logo {
    width: 78px;
    height: 78px;
  }
}
</style>
