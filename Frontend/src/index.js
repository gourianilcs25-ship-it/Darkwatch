import React from 'react'
import { createRoot } from 'react-dom/client'
import App from './App'
import './index.css'

// Prevent dev overlay from stopping the app on unhandled promise rejections
window.addEventListener('unhandledrejection', (e) => {
	// Log for debugging and prevent default to avoid React dev overlay
	// eslint-disable-next-line no-console
	console.warn('Unhandled promise rejection:', e.reason)
	e.preventDefault()
})
const container = document.getElementById('root')
const root = createRoot(container)
root.render(<App />)
