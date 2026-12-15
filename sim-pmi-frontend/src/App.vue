<script setup>
import { useRoute } from 'vue-router'
import Navbar from './components/Navbar.vue'
import WhatsAppFloating from './components/WhatsAppFloating.vue'

const route = useRoute()
</script>

<template>
  <div>
    <Navbar
  v-if="
    !['login', 'dashboard', 'admin-berita', 'admin-profil'].includes(route.name) &&
    !route.name?.startsWith('admin-') &&
    !route.name?.startsWith('manajemen-') &&
    !route.path.startsWith('/dashboard') &&
    !route.path.startsWith('/admin')
  "
  />

    <RouterView v-slot="{ Component, route: currentRoute }">
      <Transition name="page" mode="out-in">
        <component
          :is="Component"
          :key="currentRoute.path"
        />
      </Transition>
    </RouterView>

  <WhatsAppFloating
  v-if="
    !['login', 'dashboard', 'admin-berita', 'admin-profil'].includes(route.name) &&
    !route.name?.startsWith('admin-') &&
    !route.name?.startsWith('manajemen-') &&
    !route.path.startsWith('/dashboard') &&
    !route.path.startsWith('/admin')
  "
/>

  </div>
</template>

<style>
.page-enter-active,
.page-leave-active {
  transition: opacity 0.25s ease, transform 0.25s ease;
}

.page-enter-from {
  opacity: 0;
  transform: translateY(10px);
}

.page-leave-to {
  opacity: 0;
  transform: translateY(-5px);
}
</style>
