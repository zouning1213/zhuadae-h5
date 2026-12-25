interface LogoProps {
  compact?: boolean;
  className?: string;
}

const CHARS = [
  { char: '抓', className: 'logo-char-a' },
  { char: '盼', className: 'logo-char-b' },
  { char: '盼', className: 'logo-char-c' },
];

export function Logo({ compact = false, className = '' }: LogoProps) {
  return (
    <div
      className={`logo ${compact ? 'logo--compact' : ''} ${className}`}
      role="img"
      aria-label="抓盼盼"
    >
      {CHARS.map(({ char, className: charClass }) => (
        <span key={charClass} className={`logo-char ${charClass}`} aria-hidden="true">
          <span className="logo-layer logo-outline">{char}</span>
          <span className="logo-layer logo-depth">{char}</span>
          <span className="logo-layer logo-face">{char}</span>
        </span>
      ))}
      <span className="logo-spark logo-spark-1" aria-hidden="true">✦</span>
      <span className="logo-spark logo-spark-2" aria-hidden="true">✦</span>
      <span className="logo-leaf" aria-hidden="true">
        <svg viewBox="0 0 40 30" width="40" height="30">
          <path d="M12 25C11 16 19 8 30 5M26 22C25 15 26 9 30 5" fill="none" stroke="#46993e" strokeWidth="3" strokeLinecap="round" />
          <path d="M30 6C34 2 38 2 40 4C37 9 33 10 30 6Z" fill="#92de6b" stroke="#3f9239" strokeWidth="2.2" strokeLinejoin="round" />
          <circle cx="11" cy="22" r="7.5" fill="#ff5f70" stroke="#b92f42" strokeWidth="2.5" />
          <circle cx="25" cy="21" r="8" fill="#ff7585" stroke="#b92f42" strokeWidth="2.5" />
          <circle cx="8.5" cy="19" r="2.1" fill="#ffc3ca" />
          <circle cx="22" cy="17.5" r="2.3" fill="#ffd0d6" />
        </svg>
      </span>
    </div>
  );
}
