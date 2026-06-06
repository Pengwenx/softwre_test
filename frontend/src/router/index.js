import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
    meta: { public: true }
  },
  {
    path: '/',
    component: () => import('../views/Layout.vue'),
    redirect: '/dashboard',
    children: [
      { path: 'dashboard', name: 'Dashboard', component: () => import('../views/Dashboard.vue') },
      { path: 'accounts', name: 'Accounts', component: () => import('../views/AccountManage.vue') },
      { path: 'segment', name: 'Segment', component: () => import('../views/Segment.vue') },
      { path: 'flatness', name: 'Flatness', component: () => import('../views/Flatness.vue') },
      { path: 'wind', name: 'Wind', component: () => import('../views/Wind.vue') },
      { path: 'iss', name: 'ISS', component: () => import('../views/ISS.vue') },
      { path: 'preview3d', name: 'Preview3D', component: () => import('../views/Preview3D.vue') },
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to) => {
  const auth = useAuthStore()
  if (!to.meta.public && !auth.isLoggedIn) {
    return '/login'
  }
})

export default router
