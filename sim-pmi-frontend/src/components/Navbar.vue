<script setup>
import { ChevronDown } from '@lucide/vue'
</script>

<template>
  <header class="navbar">
    <div class="container navbar-content">
      <div class="brand">
        <div class="brand-logo">
            <img src="/image/logo-bp3mi.svg" alt="Logo BP3MI">
        </div>
        <div class="brand-text">
          <h2>BP3MI</h2>
          <p>Sulawesi Tenggara</p>
        </div>
      </div>

<nav class="nav-menu">
  <RouterLink to="/">Home</RouterLink>
  <RouterLink to="/profil">Profil</RouterLink>

  <!-- DROPDOWN LAYANAN -->
  <div class="nav-dropdown">
    <button type="button" class="nav-dropdown-toggle">
      Layanan
      <ChevronDown class="dropdown-arrow" />
    </button>

    <div class="nav-dropdown-menu">
      <RouterLink to="/tata-cara-pmi">
        Tata Cara Menjadi PMI
      </RouterLink>

      <RouterLink to="/layanan-pengaduan">
        Layanan Pengaduan
      </RouterLink>
    </div>
  </div>

  <RouterLink to="/pemberdayaan-pmi-purna">Pemberdayaan PMI Purna</RouterLink>
  <RouterLink to="/informasi-pmi">Informasi PMI</RouterLink>
  <RouterLink to="/karir">Karir</RouterLink>
  <RouterLink to="/berita">Berita</RouterLink>
  <RouterLink to="/smk-go-global" class="nav-feature">
    SMK Go Global
  </RouterLink>
</nav>
    </div>
  </header>
</template>
