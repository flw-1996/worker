import { request } from "@/servers/request"


// Login
export const login = (params) => {
    return request.post('/solu/auth/login', params)
}

// Register
export const register = (params) => {
    return request.post('/solu/auth/register', params)
}

// Get Azure SSO login URL
export const getAzureSSOUrl = () => {
    return request.get('/solu/auth/azure/login-url')
}

// SSO Login verification
export const ssoLogin = (params) => {
    return request.post('/solu/auth/sso/login', params)
}

// Notifications
export const getNotifications = () => request.get('/solu/notification/list')
export const getAllNotifications = () => request.get('/solu/notification/list/all')
export const createNotification = (params) => request.post('/solu/notification/create', params)
export const deleteNotification = (id) => request.delete(`/solu/notification/delete/${id}`)
export const removeNotification = (id) => request.delete(`/solu/notification/remove/${id}`)

// Export all functions from bai.js
export * from './bai.js'
