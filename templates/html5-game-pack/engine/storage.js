/**
 * Game Storage Manager
 * Handles score persistence using localStorage
 */

class GameStorage {
    static saveScore(game, score) {
        const key = `game_${game}_highscore`;
        const current = parseInt(localStorage.getItem(key)) || 0;

        if (score > current) {
            localStorage.setItem(key, score);
            return true; // New high score
        }
        return false;
    }

    static getScore(game) {
        const key = `game_${game}_highscore`;
        return parseInt(localStorage.getItem(key)) || 0;
    }

    static saveTime(game, time) {
        const key = `game_${game}_besttime`;
        const current = parseFloat(localStorage.getItem(key)) || Infinity;

        if (time < current) {
            localStorage.setItem(key, time);
            return true; // New best time
        }
        return false;
    }

    static getTime(game) {
        const key = `game_${game}_besttime`;
        return parseFloat(localStorage.getItem(key)) || null;
    }

    static resetScore(game) {
        localStorage.removeItem(`game_${game}_highscore`);
        localStorage.removeItem(`game_${game}_besttime`);
    }

    static resetAll() {
        const games = ['snake', 'flappy', 'memory', 'breakout', 'invaders'];
        games.forEach(game => this.resetScore(game));
    }
}

// Make it available globally
window.GameStorage = GameStorage;
