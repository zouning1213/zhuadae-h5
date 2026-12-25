import type { CSSProperties } from 'react';
import type { CharacterDef, PanpanDecor } from '../game/skins';

interface DecorProps {
  kind: PanpanDecor;
}

function PanpanDecorArt({ kind }: DecorProps) {
  const common = {
    className: 'pp-decor',
    viewBox: '0 0 200 200',
    'aria-hidden': true as const,
  };
  switch (kind) {
    case 'bow':
      return (
        <svg {...common}>
          <g stroke="#fff5fb" strokeWidth="4" strokeLinejoin="round">
            <path d="M158 33C140 10 116 12 120 31C123 48 145 45 158 35Z" fill="#ff7fb6" />
            <path d="M162 33C180 8 197 12 192 31C188 49 172 45 162 35Z" fill="#ff93c4" />
            <path d="M153 38C148 48 142 55 136 62L151 64C153 54 157 46 161 40Z" fill="#ff6aa8" />
            <path d="M167 38C174 48 181 55 188 60L177 66C170 55 165 47 161 41Z" fill="#ff6aa8" />
            <rect x="152" y="26" width="17" height="17" rx="6" fill="#ff5c9f" />
            <path d="M131 25C139 23 148 27 153 33" fill="none" stroke="#ffd2e6" strokeWidth="3" strokeLinecap="round" />
          </g>
        </svg>
      );
    case 'cherry':
      return (
        <svg {...common}>
          <path d="M155 42C157 28 164 18 172 10M178 39C176 27 174 17 172 10" fill="none" stroke="#4fa449" strokeWidth="5" strokeLinecap="round" />
          <path d="M172 13C180 4 191 6 197 13C189 20 179 20 172 13Z" fill="#91df68" stroke="#fff8e4" strokeWidth="3.5" />
          <circle cx="154" cy="43" r="14" fill="#ff4e61" stroke="#fff5e8" strokeWidth="4" />
          <circle cx="179" cy="40" r="15" fill="#ff6375" stroke="#fff5e8" strokeWidth="4" />
          <circle cx="149" cy="38" r="4" fill="#ffc0c7" opacity="0.88" />
          <circle cx="174" cy="34" r="4.5" fill="#ffc0c7" opacity="0.88" />
        </svg>
      );
    case 'sprout':
      return (
        <svg {...common}>
          <path d="M166 47C167 35 166 26 160 17" fill="none" stroke="#3e9645" strokeWidth="5" strokeLinecap="round" />
          <path d="M163 29C145 30 133 20 132 6C151 4 164 14 163 29Z" fill="#9ce261" stroke="#fff9e6" strokeWidth="4" strokeLinejoin="round" />
          <path d="M168 23C177 8 190 7 197 14C191 28 178 32 168 23Z" fill="#70cf58" stroke="#fff9e6" strokeWidth="4" strokeLinejoin="round" />
          <path d="M159 46C147 43 138 34 138 24C152 25 161 34 161 44Z" fill="#bbee7d" stroke="#fff9e6" strokeWidth="3.5" strokeLinejoin="round" />
        </svg>
      );
    case 'tea':
      return (
        <svg {...common}>
          <g transform="translate(11 8) rotate(-8 28 32)">
            <path d="M15 19H46L41 60C40 66 35 69 29 69C23 69 18 66 17 60Z" fill="#ffd39a" stroke="#fff9ef" strokeWidth="4" strokeLinejoin="round" />
            <path d="M15 19H46L44 34H17Z" fill="#c98a58" stroke="#fff9ef" strokeWidth="3" />
            <path d="M21 13H40L37 22H24Z" fill="#fff9ef" stroke="#b77846" strokeWidth="2.5" strokeLinejoin="round" />
            <path d="M35 15L47 1" stroke="#ff7ca8" strokeWidth="5" strokeLinecap="round" />
            <circle cx="24" cy="56" r="3.7" fill="#68402b" />
            <circle cx="31" cy="58" r="3.7" fill="#68402b" />
            <circle cx="37" cy="55" r="3.2" fill="#68402b" />
            <path d="M24 27C26 22 33 22 35 27" fill="none" stroke="#fff" strokeWidth="3" strokeLinecap="round" />
          </g>
        </svg>
      );
    case 'neon':
      return (
        <svg {...common}>
          <path d="M169 6L144 42H163L153 73L188 31H170Z" fill="#ffe34f" stroke="#7745ff" strokeWidth="5" strokeLinejoin="round" />
          <path d="M176 11L158 36" fill="none" stroke="#fffbd0" strokeWidth="3" strokeLinecap="round" />
          <path d="M127 24L131 32L139 36L131 40L127 48L123 40L115 36L123 32Z" fill="#ff91e8" stroke="#fff" strokeWidth="2.5" strokeLinejoin="round" />
        </svg>
      );
    case 'lucky':
      return (
        <svg {...common}>
          <g transform="translate(13 10) rotate(-8 28 28)">
            <path d="M4 31C4 18 18 11 32 11C46 11 59 18 58 32L52 50H11Z" fill="#ff5650" stroke="#fff7e2" strokeWidth="4" strokeLinejoin="round" />
            <path d="M8 31C19 25 43 25 55 31" fill="none" stroke="#ffd34d" strokeWidth="5" strokeLinecap="round" />
            <circle cx="31" cy="11" r="8.5" fill="#ffd34d" stroke="#fff7e2" strokeWidth="3.5" />
            <circle cx="28" cy="9" r="2.5" fill="#fff6bf" />
            <path d="M20 51V64M30 52V67M40 51V64" fill="none" stroke="#ffc93d" strokeWidth="4.5" strokeLinecap="round" />
          </g>
        </svg>
      );
    case 'specs':
      return (
        <svg {...common}>
          <g fill="rgba(255,255,255,0.22)" strokeLinecap="round">
            <circle cx="152" cy="35" r="16" stroke="#ffe56b" strokeWidth="5" />
            <circle cx="183" cy="33" r="13.5" stroke="#ffe56b" strokeWidth="5" />
            <path d="M168 34C172 30 176 30 180 33" fill="none" stroke="#ffe56b" strokeWidth="4" />
            <path d="M138 26L150 24M171 23L184 21" fill="none" stroke="#ffffff" strokeWidth="3" opacity="0.85" />
          </g>
        </svg>
      );
    case 'star':
      return (
        <svg {...common}>
          <path d="M166 5L176 23L196 26L182 42L185 63L166 53L148 63L151 42L137 26L157 23Z" fill="#ffd23f" stroke="#fffbe6" strokeWidth="4" strokeLinejoin="round" />
          <path d="M162 22L166 12L172 25" fill="none" stroke="#fff9c6" strokeWidth="3.5" strokeLinecap="round" strokeLinejoin="round" />
          <path d="M119 11L122 19L130 22L122 25L119 33L116 25L108 22L116 19Z" fill="#fff29a" stroke="#fff" strokeWidth="2.5" strokeLinejoin="round" />
        </svg>
      );
    case 'cloud':
      return (
        <svg {...common}>
          <g transform="translate(7 10)">
            <path d="M14 53C1 51 3 34 16 33C16 17 34 12 43 24C54 10 76 17 74 34C91 33 94 53 78 57H18Z" fill="#fff7fd" stroke="#ffb1de" strokeWidth="5" strokeLinejoin="round" />
            <path d="M42 45C31 37 29 30 36 27C40 26 43 30 44 33C47 27 53 25 57 29C62 35 53 42 42 45Z" fill="#ff8ec5" />
            <path d="M16 42C20 37 27 36 32 39" fill="none" stroke="#ffffff" strokeWidth="3" strokeLinecap="round" />
          </g>
          <path d="M163 19L166 26L173 29L166 32L163 39L160 32L153 29L160 26Z" fill="#b8e7ff" stroke="#fff" strokeWidth="2.5" strokeLinejoin="round" />
        </svg>
      );
    case 'knight':
      return (
        <svg {...common}>
          <g transform="translate(147 5)">
            <path d="M23 1L45 9V27C45 44 33 57 23 65C13 57 1 44 1 27V9Z" fill="#a8c7ff" stroke="#fff7dc" strokeWidth="4.5" strokeLinejoin="round" />
            <path d="M23 8V57" fill="none" stroke="#fff7dc" strokeWidth="4" />
            <path d="M8 26H38" fill="none" stroke="#ffd45d" strokeWidth="5.5" strokeLinecap="round" />
            <circle cx="23" cy="30" r="8.5" fill="#ffd45d" stroke="#fff7dc" strokeWidth="2.5" />
            <path d="M23 3V14" fill="none" stroke="#ff6565" strokeWidth="5.5" strokeLinecap="round" />
          </g>
        </svg>
      );
    case 'astro':
      return (
        <svg {...common}>
          <g transform="translate(8 8)">
            <circle cx="33" cy="36" r="22" fill="#ffd76a" stroke="#fffbe0" strokeWidth="4" />
            <ellipse cx="33" cy="37" rx="39" ry="11" fill="none" stroke="#7df2e8" strokeWidth="5" transform="rotate(-18 33 37)" />
            <circle cx="24" cy="28" r="7" fill="#ffeb9f" opacity="0.9" />
            <path d="M76 6L79 14L87 17L79 20L76 28L73 20L65 17L73 14Z" fill="#fff29a" stroke="#fff" strokeWidth="2.5" strokeLinejoin="round" />
            <circle cx="19" cy="5" r="4" fill="#b8ecff" stroke="#fff" strokeWidth="2" />
          </g>
        </svg>
      );
    case 'crown':
      return (
        <svg {...common}>
          <g transform="translate(122 3) rotate(4 36 30)">
            <path d="M8 48L3 8L22 24L36 2L50 24L68 8L64 48Z" fill="#ffd13d" stroke="#fffbe6" strokeWidth="4.5" strokeLinejoin="round" />
            <path d="M11 45C25 40 49 40 62 46L61 56C48 51 25 51 12 57Z" fill="#ffe98e" stroke="#fffbe6" strokeWidth="3.5" strokeLinejoin="round" />
            <circle cx="3" cy="8" r="5" fill="#fff3ac" stroke="#fff" strokeWidth="3" />
            <circle cx="36" cy="3" r="5.5" fill="#fff3ac" stroke="#fff" strokeWidth="3" />
            <circle cx="68" cy="8" r="5" fill="#fff3ac" stroke="#fff" strokeWidth="3" />
            <circle cx="36" cy="45" r="4.5" fill="#ff6372" stroke="#fff" strokeWidth="2" />
          </g>
          <path d="M110 41L113 49L121 52L113 55L110 63L107 55L99 52L107 49Z" fill="#fff39a" stroke="#fff" strokeWidth="2.5" strokeLinejoin="round" />
        </svg>
      );
    default:
      return null;
  }
}

interface PanpanPortraitProps {
  character: CharacterDef;
  className?: string;
  locked?: boolean;
  alt?: string;
}

/**
 * Circular photo sticker used for all 盼盼 skin portraits. It intentionally
 * shares the `.goose-portrait` class so every existing size context (avatar,
 * stamp card, collectible reward, win stage…) sizes both skin packs alike.
 */
export function PanpanPortrait({ character, className = '', locked = false, alt }: PanpanPortraitProps) {
  const style = {
    ['--pp-accent' as string]: character.accent,
    ['--pp-accent2' as string]: character.accent2,
  } as CSSProperties;
  return (
    <span
      className={`goose-portrait panpan-portrait pp-decor-${character.decor ?? 'bow'} ${
        locked ? 'is-locked' : ''
      } ${className}`}
      style={style}
      role={locked ? undefined : 'img'}
      aria-label={locked ? undefined : (alt ?? character.name)}
      aria-hidden={locked ? true : undefined}
      data-skin={character.id}
      data-pack="panpan"
    >
      <span className="pp-halo" aria-hidden="true" />
      <span className="pp-frame">
        <img src={character.image} alt="" draggable={false} loading="lazy" />
      </span>
      <span className="pp-gloss" aria-hidden="true" />
      {!locked && character.decor && <PanpanDecorArt kind={character.decor} />}
    </span>
  );
}
