// Service Worker for HTML5 Game Pack
const CACHE_NAME = 'game-pack-v1';
const urlsToCache = [
  '/',
  '/index.html',
  '/engine/game.js',
  '/engine/storage.js',
  '/engine/sound.js',
  '/games/snake/index.html',
  '/games/flappy/index.html',
  '/games/memory/index.html',
  '/games/breakout/index.html',
  '/games/invaders/index.html'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then((cache) => cache.addAll(urlsToCache))
  );
});

self.addEventListener('fetch', (event) => {
  event.respondWith(
    caches.match(event.request)
      .then((response) => response || fetch(event.request))
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames.map((cacheName) => {
          if (cacheName !== CACHE_NAME) {
            return caches.delete(cacheName);
          }
        })
      );
    })
  );
});
