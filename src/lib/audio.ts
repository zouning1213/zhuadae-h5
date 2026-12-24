type SoundName =
  | 'click'
  | 'pick'
  | 'match'
  | 'invalid'
  | 'prop'
  | 'toss'
  | 'win'
  | 'lose'
  | 'tick'
  | 'revive'
  | 'star'
  | 'unlock';

const MUSIC_STEP_SECONDS = 0.25;
const C5 = 523.25;
const D5 = 587.33;
const E5 = 659.25;
const G5 = 783.99;
const A5 = 880;
const C6 = 1046.5;
const D6 = 1174.66;
const E6 = 1318.51;
const G6 = 1567.98;

const MELODY: Array<number | null> = [
  C5, E5, G5, E5,
  A5, G5, E5, null,
  D5, E5, G5, A5,
  G5, E5, D5, null,
  C5, E5, G5, C6,
  A5, G5, E5, D5,
  E5, G5, A5, G5,
  E5, D5, C5, null,
];

const BASS: Array<number | null> = [
  130.81, null, null, null, 196.0, null, null, null,
  146.83, null, null, null, 196.0, null, null, null,
  130.81, null, null, null, 174.61, null, null, null,
  164.81, null, null, null, 130.81, null, null, null,
];

class AudioEngine {
  private ctx: AudioContext | null = null;
  private master: GainNode | null = null;
  private musicBus: GainNode | null = null;
  private soundEnabled = true;
  private musicEnabled = true;
  private musicTimer: number | null = null;
  private musicStep = 0;
  private nextStepTime = 0;

  configure(settings: { sound: boolean; music: boolean }): void {
    this.soundEnabled = settings.sound;
    this.musicEnabled = settings.music;
    if (!this.musicEnabled) this.stopMusic();
  }

  /** Call from a user gesture. Creates the context lazily and starts the loop. */
  unlock(): void {
    const ctx = this.ensure();
    if (!ctx) return;
    if (this.musicEnabled) this.startMusic();
  }

  private ensure(): AudioContext | null {
    if (typeof window === 'undefined') return null;
    if (!this.ctx) {
      const Ctor =
        window.AudioContext ||
        (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
      if (!Ctor) return null;
      try {
        this.ctx = new Ctor();
        this.master = this.ctx.createGain();
        this.master.gain.value = 0.7;
        this.master.connect(this.ctx.destination);
        this.musicBus = this.ctx.createGain();
        this.musicBus.gain.value = 0.48;
        this.musicBus.connect(this.master);
      } catch {
        this.ctx = null;
      }
    }
    if (this.ctx && this.ctx.state === 'suspended') {
      void this.ctx.resume().catch(() => undefined);
    }
    return this.ctx;
  }

  private tone(
    frequency: number,
    startOffset: number,
    duration: number,
    options: {
      type?: OscillatorType;
      gain?: number;
      endFrequency?: number;
      bus?: GainNode | null;
    } = {},
  ): void {
    const ctx = this.ctx;
    if (!ctx) return;
    const start = ctx.currentTime + Math.max(0, startOffset);
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.type = options.type ?? 'sine';
    osc.frequency.setValueAtTime(Math.max(30, frequency), start);
    if (options.endFrequency) {
      osc.frequency.exponentialRampToValueAtTime(Math.max(30, options.endFrequency), start + duration);
    }
    const peak = options.gain ?? 0.12;
    gain.gain.setValueAtTime(0.0001, start);
    gain.gain.exponentialRampToValueAtTime(peak, start + Math.min(0.025, duration * 0.3));
    gain.gain.exponentialRampToValueAtTime(0.0001, start + duration);
    osc.connect(gain);
    gain.connect(options.bus ?? this.master ?? ctx.destination);
    osc.start(start);
    osc.stop(start + duration + 0.03);
  }

  private noise(
    startOffset: number,
    duration: number,
    options: { gain?: number; from?: number; to?: number } = {},
  ): void {
    const ctx = this.ctx;
    if (!ctx) return;
    const start = ctx.currentTime + startOffset;
    const frames = Math.max(1, Math.floor(ctx.sampleRate * duration));
    const buffer = ctx.createBuffer(1, frames, ctx.sampleRate);
    const data = buffer.getChannelData(0);
    for (let i = 0; i < frames; i += 1) {
      data[i] = (Math.random() * 2 - 1) * (1 - i / frames);
    }
    const source = ctx.createBufferSource();
    source.buffer = buffer;
    const filter = ctx.createBiquadFilter();
    filter.type = 'bandpass';
    filter.Q.value = 0.9;
    filter.frequency.setValueAtTime(options.from ?? 500, start);
    filter.frequency.exponentialRampToValueAtTime(options.to ?? 1800, start + duration);
    const gain = ctx.createGain();
    gain.gain.setValueAtTime(options.gain ?? 0.1, start);
    gain.gain.exponentialRampToValueAtTime(0.0001, start + duration);
    source.connect(filter);
    filter.connect(gain);
    gain.connect(this.master ?? ctx.destination);
    source.start(start);
    source.stop(start + duration + 0.02);
  }

  play(name: SoundName): void {
    if (!this.soundEnabled) return;
    const ctx = this.ensure();
    if (!ctx) return;

    switch (name) {
      case 'click':
        this.tone(520, 0, 0.06, { type: 'triangle', gain: 0.12, endFrequency: 660 });
        break;
      case 'pick':
        this.tone(560, 0, 0.09, { type: 'triangle', gain: 0.16, endFrequency: 860 });
        this.tone(1120, 0.02, 0.05, { type: 'sine', gain: 0.05 });
        break;
      case 'match':
        this.tone(659.25, 0, 0.12, { type: 'triangle', gain: 0.17 });
        this.tone(783.99, 0.065, 0.12, { type: 'triangle', gain: 0.17 });
        this.tone(1046.5, 0.13, 0.2, { type: 'triangle', gain: 0.18 });
        this.tone(1567.98, 0.17, 0.16, { type: 'sine', gain: 0.08 });
        this.noise(0.03, 0.22, { gain: 0.045, from: 1800, to: 3800 });
        break;
      case 'invalid':
        this.tone(170, 0, 0.09, { type: 'sawtooth', gain: 0.07, endFrequency: 110 });
        this.tone(140, 0.09, 0.11, { type: 'sawtooth', gain: 0.06, endFrequency: 95 });
        break;
      case 'prop':
        this.tone(420, 0, 0.14, { type: 'sine', gain: 0.11, endFrequency: 780 });
        this.tone(920, 0.07, 0.09, { type: 'triangle', gain: 0.07 });
        break;
      case 'toss':
        this.tone(160, 0, 0.22, { type: 'sine', gain: 0.2, endFrequency: 64 });
        this.noise(0.02, 0.3, { gain: 0.09, from: 450, to: 1900 });
        this.tone(280, 0.18, 0.14, { type: 'triangle', gain: 0.06, endFrequency: 390 });
        break;
      case 'win':
        [C5, E5, G5, C6, E6].forEach((frequency, index) => {
          this.tone(frequency, index * 0.095, 0.24, { type: 'triangle', gain: 0.17 });
        });
        this.tone(523.25, 0.52, 0.55, { type: 'triangle', gain: 0.1 });
        this.tone(659.25, 0.52, 0.55, { type: 'triangle', gain: 0.1 });
        this.tone(783.99, 0.52, 0.55, { type: 'triangle', gain: 0.1 });
        this.tone(1046.5, 0.52, 0.65, { type: 'sine', gain: 0.09 });
        [G6, E6, D6, C6].forEach((frequency, index) => {
          this.tone(frequency, 0.68 + index * 0.07, 0.16, { type: 'sine', gain: 0.055 });
        });
        break;
      case 'lose':
        this.tone(392, 0, 0.2, { type: 'triangle', gain: 0.13 });
        this.tone(329.63, 0.18, 0.22, { type: 'triangle', gain: 0.13 });
        this.tone(261.63, 0.38, 0.28, { type: 'triangle', gain: 0.12 });
        this.tone(196, 0.62, 0.42, { type: 'sine', gain: 0.12, endFrequency: 174 });
        break;
      case 'tick':
        this.tone(900, 0, 0.045, { type: 'sine', gain: 0.055 });
        break;
      case 'revive':
        this.tone(330, 0, 0.32, { type: 'sine', gain: 0.12, endFrequency: 990 });
        this.tone(523.25, 0.26, 0.18, { type: 'triangle', gain: 0.1 });
        this.tone(783.99, 0.31, 0.2, { type: 'triangle', gain: 0.11 });
        this.tone(1046.5, 0.36, 0.32, { type: 'triangle', gain: 0.12 });
        break;
      case 'star':
        this.tone(1318.51, 0, 0.18, { type: 'sine', gain: 0.11 });
        this.tone(1760, 0.05, 0.22, { type: 'sine', gain: 0.08 });
        break;
      case 'unlock':
        this.tone(523.25, 0, 0.16, { type: 'triangle', gain: 0.12 });
        this.tone(659.25, 0.08, 0.16, { type: 'triangle', gain: 0.12 });
        this.tone(783.99, 0.16, 0.18, { type: 'triangle', gain: 0.12 });
        this.tone(1046.5, 0.24, 0.34, { type: 'triangle', gain: 0.14 });
        break;
      default:
        break;
    }
  }

  private startMusic(): void {
    const ctx = this.ensure();
    if (!ctx || this.musicTimer !== null) return;
    this.nextStepTime = ctx.currentTime + 0.12;
    this.musicStep = 0;
    this.musicTimer = window.setInterval(() => this.scheduleMusic(), 90);
    this.scheduleMusic();
  }

  private stopMusic(): void {
    if (this.musicTimer !== null) {
      window.clearInterval(this.musicTimer);
      this.musicTimer = null;
    }
  }

  private scheduleMusic(): void {
    const ctx = this.ctx;
    if (!ctx || !this.musicEnabled) return;
    if (ctx.state !== 'running') return;
    if (this.nextStepTime < ctx.currentTime - 0.5) {
      this.nextStepTime = ctx.currentTime + 0.08;
    }
    while (this.nextStepTime < ctx.currentTime + 0.45) {
      const step = this.musicStep % MELODY.length;
      const offset = Math.max(0, this.nextStepTime - ctx.currentTime);
      const note = MELODY[step];
      if (note) {
        const duration = step % 4 === 3 ? 0.36 : 0.42;
        this.tone(note, offset, duration, {
          type: 'triangle',
          gain: step % 4 === 0 ? 0.075 : 0.055,
          bus: this.musicBus,
        });
        if (step % 2 === 0) {
          this.tone(note * 2, offset + 0.015, 0.18, {
            type: 'sine',
            gain: 0.018,
            bus: this.musicBus,
          });
        }
      }
      const bass = BASS[step];
      if (bass) {
        this.tone(bass, offset, 0.5, { type: 'sine', gain: 0.06, bus: this.musicBus });
      }
      this.nextStepTime += MUSIC_STEP_SECONDS;
      this.musicStep += 1;
    }
  }
}

export const audio = new AudioEngine();
