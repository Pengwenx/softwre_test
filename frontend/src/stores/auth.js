import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('token') || '')
  const username = ref(localStorage.getItem('username') || '')
  const permissions = ref(JSON.parse(localStorage.getItem('permissions') || '{}'))

  const isLoggedIn = computed(() => !!token.value)
  const isSuperUser = computed(() => permissions.value.is_superuser === true)

  function setAuth(accessToken, user) {
    token.value = accessToken
    username.value = user
    localStorage.setItem('token', accessToken)
    localStorage.setItem('username', user)
  }

  function setPermissions(perms) {
    permissions.value = perms
    localStorage.setItem('permissions', JSON.stringify(perms))
  }

  function logout() {
    token.value = ''
    username.value = ''
    permissions.value = {}
    localStorage.removeItem('token')
    localStorage.removeItem('username')
    localStorage.removeItem('permissions')
  }

  return { token, username, permissions, isLoggedIn, isSuperUser, setAuth, setPermissions, logout }
})
