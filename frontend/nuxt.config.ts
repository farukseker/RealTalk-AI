// https://nuxt.com/docs/api/configuration/nuxt-config
import tailwindcss from "@tailwindcss/vite";

export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  devtools: { enabled: true },
  app: {
    head: {
      link: [
        {
          rel: 'manifest',
          href: '/manifest.webmanifest',
        },
      ],
    },
  },
  css: ['~/assets/css/main.css'],
  modules: ['@nuxt/ui', '@pinia/nuxt', '@vesp/nuxt-fontawesome', '@vite-pwa/nuxt'],
  vite: {
    plugins: [
      tailwindcss(),
    ],
  },
    ssr: false,
    routeRules: {
    '/': {
      headers: {
        'x-nuxt-override': 'true'
      }
    }
  },
  colorMode: {
    preference: 'system',
    dataValue: 'theme', // <html data-theme="">
    classSuffix: '',
  },
  runtimeConfig: {
    public: {
      API_HOST: process.env.NUXT_PUBLIC_API_HOST,
    }
  },
  pwa: {
      workbox: {
        globPatterns: [
          '**/*',  // ya da sadece ihtiyacın olanları yaz
          // "**/_payload.json", // bunu kaldır
        ],
        globIgnores: [
          '**/node_modules/**/*',
          'sw.js',
          'workbox-*.js',
        ],
      },
      registerType: 'autoUpdate',
      manifest: {
        name: 'Medicine Tracker',
        short_name: 'Pars Meds',
        description: 'Tracker',
        theme_color: '#ffffff',
        "icons": [
          {
            "src": "/icons/launchericon-192-192.png",
            "sizes": "192x192",
            "type": "image/png"
          },
          {
            "src": "/icons/launchericon-512-512.png",
            "sizes": "512x512",
            "type": "image/png"
          }
        ],
        "screenshots": [
          {
            "src": "/screenshots/mobile-home.png",
            "sizes": "500x778",
            "type": "image/png",
            "form_factor": "narrow"
          },
          {
            "src": "/screenshots/desktop-dashboard.png",
            "sizes": "1280x720",
            "type": "image/png",
            "form_factor": "wide"
          }
        ]
      },
    },
})