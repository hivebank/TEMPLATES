# HTML5 Game Pack

A collection of 5 classic arcade games built with pure HTML5 Canvas and JavaScript. Features PWA support, local score persistence, sound effects, and mobile-friendly controls.

## Games Included

1. **Snake** 🐍 - Classic snake game with grid-based movement
2. **Flappy Bird** 🐦 - Tap to flap through pipes
3. **Memory Match** 🎴 - Find matching pairs of cards
4. **Breakout** 🧱 - Break bricks with paddle and ball
5. **Space Invaders** 👾 - Defend Earth from alien invasion

## Features

- **5 Complete Games**: Each fully playable with unique mechanics
- **PWA Support**: Install as a standalone app on any device
- **Score Persistence**: High scores saved locally
- **Sound Effects**: Web Audio API-based sound effects
- **Mobile Responsive**: Touch controls and adaptive layouts
- **Shared Engine**: Common game utilities and helpers
- **Offline Play**: Service worker caching for offline gameplay
- **No Dependencies**: Pure vanilla JavaScript

## Quick Start

### Option 1: Direct File Access

```bash
# Open in browser
open index.html

# Or use a local server
python -m http.server 8000
# Visit http://localhost:8000
```

### Option 2: Live Server (VS Code)

1. Install "Live Server" extension
2. Right-click `index.html`
3. Select "Open with Live Server"

### Option 3: Deploy to Web

Upload to any static hosting:
- GitHub Pages
- Netlify
- Vercel
- Firebase Hosting

## Game Controls

### Snake 🐍
- **Arrow Keys** or **WASD**: Change direction
- **R**: Restart game

### Flappy Bird 🐦
- **Space** / **Click** / **Tap**: Flap wings
- Click to restart after game over

### Memory Match 🎴
- **Click** cards to flip
- Match pairs to clear the board

### Breakout 🧱
- **Arrow Keys** / **Mouse**: Move paddle
- Break all bricks to win

### Space Invaders 👾
- **Arrow Keys**: Move spaceship
- **Space**: Shoot
- Destroy all aliens to win

## Project Structure

```
html5-game-pack/
├── index.html              # Game selection menu
├── manifest.json           # PWA manifest
├── sw.js                   # Service worker
├── engine/                 # Shared game engine
│   ├── game.js            # Base game class
│   ├── storage.js         # Score persistence
│   └── sound.js           # Sound effects
├── games/
│   ├── snake/
│   ├── flappy/
│   ├── memory/
│   ├── breakout/
│   └── invaders/
├── assets/
│   ├── sounds/            # Sound effects (optional)
│   └── images/            # Icons and sprites
└── README.md
```

## Shared Game Engine

All games use a common engine with these utilities:

### GameEngine Class
```javascript
const game = new GameEngine('canvasId', width, height);

// Drawing
game.clear(color);
game.drawRect(x, y, width, height, color);
game.drawCircle(x, y, radius, color);
game.drawText(text, x, y, color, size, align);

// Collision detection
game.checkCollision(rect1, rect2);

// Input handling
if (game.keys.ArrowUp) { /* ... */ }

// Utilities
game.randomInt(min, max);
```

### GameStorage Class
```javascript
// Save high score
GameStorage.saveScore('snake', 150);

// Get high score
const highScore = GameStorage.getScore('snake');

// Save best time
GameStorage.saveTime('memory', 45.2);

// Reset scores
GameStorage.resetAll();
```

### GameSound Class
```javascript
const sound = new GameSound();

// Predefined sounds
sound.playJump();
sound.playScore();
sound.playDeath();
sound.playClick();
sound.playWin();

// Custom beep
sound.beep(frequency, duration, volume);

// Toggle sound
sound.toggle();
```

## PWA Installation

The game pack can be installed as a Progressive Web App:

1. Visit the site in a modern browser
2. Click the install prompt (or browser menu)
3. App will be added to your home screen/app drawer
4. Works offline after first visit

### PWA Features

- **Offline Support**: Games playable without internet
- **App-like Experience**: Fullscreen, no browser UI
- **Home Screen Icon**: Quick access like native apps
- **Caching**: Fast load times after first visit

## Customization

### Adding Your Own Game

1. Create directory in `games/`
2. Create `index.html` with your game
3. Use shared engine:
```javascript
<script src="../../engine/game.js"></script>
<script src="../../engine/storage.js"></script>
<script src="../../engine/sound.js"></script>
```

4. Add to main `index.html`:
```html
<div class="game-card" onclick="location.href='games/yourgame/index.html'">
    <div class="game-icon">🎮</div>
    <h2>Your Game</h2>
    <p>Description</p>
    <div class="high-score">High Score: <span id="yourgame-score">0</span></div>
</div>
```

### Modifying Existing Games

Each game is self-contained in its directory. Open the `index.html` file and modify:

- **Game Speed**: Adjust update intervals
- **Difficulty**: Change spawn rates, speeds, etc.
- **Appearance**: Modify colors, sizes in CSS/JS
- **Controls**: Add/change key bindings

### Custom Sound Effects

Replace the dummy sounds in `engine/sound.js` with real audio files:

```javascript
// Load and play audio files
const audio = new Audio('path/to/sound.mp3');
audio.play();
```

## Browser Compatibility

- **Chrome/Edge**: Full support
- **Firefox**: Full support
- **Safari**: Full support (iOS 11.3+)
- **Mobile Browsers**: Touch-optimized

## Performance

- **60 FPS**: Smooth gameplay on modern devices
- **Low CPU**: Optimized game loops
- **Small Size**: ~50KB total (uncompressed)
- **Fast Loading**: Minimal dependencies

## Development

### Testing Locally

```bash
# Simple HTTP server
python -m http.server 8000

# Or with Node.js
npx serve

# Or with PHP
php -S localhost:8000
```

### Debugging

Open browser DevTools (F12):
- Console: View errors and logs
- Network: Check resource loading
- Application: Inspect service worker and storage

### Performance Monitoring

```javascript
// Add FPS counter to any game
let lastTime = 0;
let fps = 0;

function gameLoop(timestamp) {
    fps = Math.round(1000 / (timestamp - lastTime));
    lastTime = timestamp;
    console.log('FPS:', fps);
    // ... rest of game loop
}
```

## Known Issues

- Safari may require user interaction before playing sounds
- Some older mobile browsers may have touch input delays
- PWA install prompt varies by browser

## Future Enhancements

- Online multiplayer support
- Leaderboards (backend required)
- More games (Tetris, Pac-Man, etc.)
- Achievements system
- Game statistics/analytics
- Customizable themes
- Gamepad support

## Contributing

To add a new game:
1. Fork this repository
2. Create your game in `games/newgame/`
3. Use shared engine for common functionality
4. Add to main menu
5. Test on mobile and desktop
6. Submit pull request

## License

MIT License - feel free to use these games in your projects!

## Credits

Inspired by classic arcade games. Built with vanilla JavaScript and HTML5 Canvas.

## Screenshots

See the `/screenshots` folder for game screenshots.
