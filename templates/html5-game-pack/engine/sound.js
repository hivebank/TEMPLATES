/**
 * Game Sound Manager
 * Web Audio API for sound effects
 */

class GameSound {
    constructor() {
        this.audioContext = null;
        this.enabled = true;
        this.init();
    }

    init() {
        try {
            this.audioContext = new (window.AudioContext || window.webkitAudioContext)();
        } catch (e) {
            console.warn('Web Audio API not supported');
            this.enabled = false;
        }
    }

    // Generate beep sound
    beep(frequency = 440, duration = 0.1, volume = 0.3) {
        if (!this.enabled || !this.audioContext) return;

        const oscillator = this.audioContext.createOscillator();
        const gainNode = this.audioContext.createGain();

        oscillator.connect(gainNode);
        gainNode.connect(this.audioContext.destination);

        oscillator.frequency.value = frequency;
        oscillator.type = 'square';

        gainNode.gain.setValueAtTime(volume, this.audioContext.currentTime);
        gainNode.gain.exponentialRampToValueAtTime(0.01, this.audioContext.currentTime + duration);

        oscillator.start(this.audioContext.currentTime);
        oscillator.stop(this.audioContext.currentTime + duration);
    }

    // Predefined sound effects
    playJump() {
        this.beep(600, 0.1);
    }

    playScore() {
        this.beep(800, 0.15);
    }

    playDeath() {
        this.beep(200, 0.3);
    }

    playClick() {
        this.beep(400, 0.05);
    }

    playWin() {
        setTimeout(() => this.beep(523, 0.1), 0);
        setTimeout(() => this.beep(659, 0.1), 100);
        setTimeout(() => this.beep(784, 0.2), 200);
    }

    toggle() {
        this.enabled = !this.enabled;
        return this.enabled;
    }
}

// Make it available globally
window.GameSound = GameSound;
