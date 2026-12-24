interface LogoProps {
  compact?: boolean;
  className?: string;
}

const CHARS = [
  { char: '抓', className: 'logo-char-a' },
  { char: '大', className: 'logo-char-b' },
  { char: '鹅', className: 'logo-char-c' },
];

export function Logo({ compact = false, className = '' }: LogoProps) {
  return (
    <div
      className={`logo ${compact ? 'logo--compact' : ''} ${className}`}
      role="img"
      aria-label="抓大鹅"
    >
      {CHARS.map(({ char, className: charClass }) => (
        <span key={char} className={`logo-char ${charClass}`} aria-hidden="true">
          <span className="logo-layer logo-outline">{char}</span>
          <span className="logo-layer logo-depth">{char}</span>
          <span className="logo-layer logo-face">{char}</span>
        </span>
      ))}
      <span className="logo-spark logo-spark-1" aria-hidden="true">✦</span>
      <span className="logo-spark logo-spark-2" aria-hidden="true">✦</span>
      <span className="logo-leaf" aria-hidden="true">
        <svg viewBox="0 0 36 26" width="36" height="26">
          <path d="M3 22C8 8 21 2 33 4C31 16 21 24 6 24Z" fill="#79d65a" stroke="#3f9b3f" strokeWidth="2.4" />
          <path d="M4 22C11 14 19 10 29 7" fill="none" stroke="#3f9b3f" strokeWidth="2" strokeLinecap="round" />
        </svg>
      </span>
    </div>
  );
}
