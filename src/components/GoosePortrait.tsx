import { assetUrl } from '../game/items';
import { GOOSE_BY_ID, type AccessoryKind } from '../game/geese';
import { getCharacter } from '../game/skins';
import { useSkin } from '../hooks/useSkin';
import { PanpanPortrait } from './PanpanPortrait';

interface GoosePortraitProps {
  gooseId: string;
  className?: string;
  locked?: boolean;
  alt?: string;
}

function Accessory({ kind }: { kind: AccessoryKind }) {
  const common = {
    className: 'goose-accessory',
    viewBox: '0 0 256 256',
    'aria-hidden': true as const,
  };
  switch (kind) {
    case 'scarf':
      return (
        <svg {...common}>
          <defs>
            <linearGradient id="scarfGrad" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0" stopColor="#ff8a55" />
              <stop offset="0.55" stopColor="#f24f42" />
              <stop offset="1" stopColor="#cf2f32" />
            </linearGradient>
          </defs>
          <path d="M50 124C62 135 76 138 91 133L89 149C74 154 58 149 46 138Z" fill="url(#scarfGrad)" stroke="#b52a2d" strokeWidth="2.4" />
          <path d="M46 138C40 150 38 163 42 176L56 170C51 160 52 150 57 143Z" fill="#e33d3e" stroke="#b52a2d" strokeWidth="2.2" strokeLinejoin="round" />
          <path d="M52 144C58 153 64 163 66 175L79 168C74 158 68 149 63 140Z" fill="#ff6a4d" stroke="#b52a2d" strokeWidth="2.2" strokeLinejoin="round" />
          <path d="M50 127C62 136 75 139 89 135" fill="none" stroke="#ffd0a6" strokeWidth="2.2" strokeLinecap="round" opacity="0.75" />
        </svg>
      );
    case 'leaf':
      return (
        <svg {...common}>
          <defs>
            <linearGradient id="leafGrad" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0" stopColor="#b6ef68" />
              <stop offset="1" stopColor="#4eb848" />
            </linearGradient>
          </defs>
          <path d="M58 35C58 22 67 11 81 7C82 22 74 33 58 35Z" fill="url(#leafGrad)" stroke="#3d8d37" strokeWidth="2.4" strokeLinejoin="round" />
          <path d="M51 37C42 27 42 15 50 6C61 15 62 28 56 37Z" fill="#ffbe3d" stroke="#cf7c1c" strokeWidth="2.4" strokeLinejoin="round" />
          <path d="M55 35C60 26 67 18 76 12" fill="none" stroke="#3d8d37" strokeWidth="2.2" strokeLinecap="round" />
          <circle cx="43" cy="17" r="2.4" fill="#fff2b5" />
        </svg>
      );
    case 'sprout':
      return (
        <svg {...common}>
          <path d="M57 38C56 29 57 22 60 13" fill="none" stroke="#3e9641" strokeWidth="4" strokeLinecap="round" />
          <path d="M59 20C46 21 38 14 37 5C50 3 59 10 59 20Z" fill="#9be25f" stroke="#3e9641" strokeWidth="2.4" strokeLinejoin="round" />
          <path d="M60 15C68 4 80 2 90 6C85 17 74 22 60 19Z" fill="#72cf50" stroke="#3e9641" strokeWidth="2.4" strokeLinejoin="round" />
          <path d="M57 35C47 33 41 27 39 20C49 20 56 25 58 32Z" fill="#b4ee72" stroke="#3e9641" strokeWidth="2.2" strokeLinejoin="round" />
        </svg>
      );
    case 'bow':
      return (
        <svg {...common}>
          <defs>
            <linearGradient id="bowGrad" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0" stopColor="#ffc2dc" />
              <stop offset="1" stopColor="#f35b9e" />
            </linearGradient>
          </defs>
          <path d="M55 34C43 17 22 17 20 31C18 45 39 48 55 38Z" fill="url(#bowGrad)" stroke="#c7387b" strokeWidth="2.6" strokeLinejoin="round" />
          <path d="M60 34C72 15 94 15 97 29C100 44 78 48 60 38Z" fill="url(#bowGrad)" stroke="#c7387b" strokeWidth="2.6" strokeLinejoin="round" />
          <path d="M52 33C54 42 46 53 36 55" fill="none" stroke="#f36ba8" strokeWidth="7" strokeLinecap="round" />
          <path d="M62 34C64 43 72 51 82 53" fill="none" stroke="#ff9bc6" strokeWidth="7" strokeLinecap="round" />
          <rect x="49" y="26" width="17" height="17" rx="6" fill="#ff7bb5" stroke="#c7387b" strokeWidth="2.6" />
          <circle cx="40" cy="31" r="3.2" fill="#fff0f7" opacity="0.9" />
        </svg>
      );
    case 'chef':
      return (
        <svg {...common}>
          <defs>
            <linearGradient id="chefGrad" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#ffffff" />
              <stop offset="1" stopColor="#e5e9f4" />
            </linearGradient>
          </defs>
          <g stroke="#c0c7d9" strokeWidth="2.6" strokeLinejoin="round">
            <path d="M43 17C29 14 23 28 32 36C24 47 37 56 48 48C58 57 75 52 75 43C92 45 102 28 88 21C88 8 70 5 63 15C56 8 47 10 43 17Z" fill="url(#chefGrad)" />
            <rect x="40" y="42" width="45" height="16" rx="6" fill="#fff" />
            <path d="M47 52H79" fill="none" stroke="#aeb7ca" strokeWidth="2.4" strokeLinecap="round" />
          </g>
          <path d="M55 25C53 31 54 35 56 40M69 25C69 31 69 35 67 40" fill="none" stroke="#d6dbe8" strokeWidth="2.4" strokeLinecap="round" />
        </svg>
      );
    case 'lucky':
      return (
        <svg {...common}>
          <defs>
            <linearGradient id="luckyGrad" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#ff5d44" />
              <stop offset="1" stopColor="#c92429" />
            </linearGradient>
          </defs>
          <path d="M31 42C38 31 47 24 57 23C68 24 78 31 86 42L82 47C69 43 46 43 35 47Z" fill="url(#luckyGrad)" stroke="#99181d" strokeWidth="2.6" strokeLinejoin="round" />
          <path d="M28 43C42 38 73 38 89 44L86 52C72 48 45 48 32 52Z" fill="#ffd04a" stroke="#b87a13" strokeWidth="2.4" strokeLinejoin="round" />
          <circle cx="57" cy="20" r="7" fill="#ffd85a" stroke="#b87a13" strokeWidth="2.4" />
          <path d="M47 32L57 26L68 32" fill="none" stroke="#ffd04a" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" />
          <circle cx="57" cy="44" r="3.3" fill="#58d2ff" stroke="#1888b5" strokeWidth="1.5" />
        </svg>
      );
    case 'shades':
      return (
        <svg {...common}>
          <path d="M37 66C47 58 59 57 72 61" fill="none" stroke="#22242b" strokeWidth="4.5" strokeLinecap="round" />
          <rect x="13" y="61" width="34" height="20" rx="10" fill="#20222b" stroke="#090b11" strokeWidth="2.4" />
          <path d="M19 66C25 63 33 63 39 66" fill="none" stroke="#77839f" strokeWidth="2.4" strokeLinecap="round" />
          <path d="M15 67L25 78" fill="none" stroke="#fff" strokeWidth="2" opacity="0.3" />
        </svg>
      );
    case 'star':
      return (
        <svg {...common}>
          <defs>
            <linearGradient id="starGrad" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0" stopColor="#fff38c" />
              <stop offset="1" stopColor="#ffb21e" />
            </linearGradient>
          </defs>
          <path d="M62 9L68 21L82 23L72 34L75 48L62 41L49 48L52 34L42 23L56 21Z" fill="url(#starGrad)" stroke="#c67a14" strokeWidth="2.6" strokeLinejoin="round" />
          <path d="M57 23L62 16L66 24" fill="none" stroke="#fff8c5" strokeWidth="2.2" strokeLinecap="round" />
          <path d="M24 18L26 23L31 25L26 27L24 32L22 27L17 25L22 23Z" fill="#fff3a0" />
          <path d="M95 40L96.5 44L101 45.5L96.5 47L95 51L93.5 47L89 45.5L93.5 44Z" fill="#fff3a0" />
        </svg>
      );
    case 'flower':
      return (
        <svg {...common}>
          {[
            [35, 34, '#ff9dc8'],
            [56, 25, '#fff2a8'],
            [78, 34, '#ffb3d6'],
            [93, 47, '#fff2a8'],
          ].map(([cx, cy, color], i) => (
            <g key={i} transform={`translate(${cx} ${cy})`}>
              {[0, 72, 144, 216, 288].map((angle) => (
                <ellipse key={angle} cx="0" cy="-6.5" rx="4.6" ry="6.2" fill={color as string} stroke="#c85387" strokeWidth="1.5" transform={`rotate(${angle})`} />
              ))}
              <circle r="3.5" fill="#ffd64f" stroke="#c8891c" strokeWidth="1.2" />
            </g>
          ))}
          <path d="M38 37C52 31 72 34 88 45" fill="none" stroke="#6cc75a" strokeWidth="4.5" strokeLinecap="round" />
        </svg>
      );
    case 'helmet':
      return (
        <svg {...common}>
          <defs>
            <linearGradient id="helmetGrad" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#eaf3ff" />
              <stop offset="0.55" stopColor="#9cb9e8" />
              <stop offset="1" stopColor="#6787c1" />
            </linearGradient>
          </defs>
          <path d="M70 17C78 4 96 4 98 16C86 14 80 22 77 32Z" fill="#ff5c55" stroke="#b53135" strokeWidth="2.4" strokeLinejoin="round" />
          <path d="M27 55C27 25 43 13 57 13C74 13 88 29 88 55Z" fill="url(#helmetGrad)" stroke="#476397" strokeWidth="2.8" strokeLinejoin="round" />
          <path d="M31 49C43 44 74 44 85 49L85 58C72 53 44 53 30 58Z" fill="#ffd24f" stroke="#a16c16" strokeWidth="2.4" strokeLinejoin="round" />
          <path d="M58 19L62 41L58 48L54 41Z" fill="#ffe07b" opacity="0.9" />
          <circle cx="35" cy="43" r="2.8" fill="#fff" opacity="0.8" />
          <circle cx="80" cy="42" r="2.2" fill="#fff" opacity="0.7" />
        </svg>
      );
    case 'astro':
      return (
        <svg {...common}>
          <circle cx="55" cy="70" r="44" fill="#bff4ff" fillOpacity="0.22" stroke="#f7fdff" strokeWidth="6" />
          <circle cx="55" cy="70" r="44" fill="none" stroke="#5ab7df" strokeWidth="2" opacity="0.65" />
          <path d="M53 26C57 16 66 13 74 13" fill="none" stroke="#edfaff" strokeWidth="4" strokeLinecap="round" />
          <circle cx="77" cy="12" r="5" fill="#ffcc48" stroke="#b17516" strokeWidth="2" />
          <path d="M22 52C30 40 42 33 54 32" fill="none" stroke="#fff" strokeWidth="5" strokeLinecap="round" opacity="0.85" />
          <path d="M27 104C43 114 73 114 88 102L92 115C76 129 44 128 25 116Z" fill="#6ca6ea" stroke="#3f6da8" strokeWidth="2.8" strokeLinejoin="round" />
          <rect x="47" y="115" width="27" height="12" rx="5" fill="#ffcc48" stroke="#a77319" strokeWidth="2.4" />
        </svg>
      );
    case 'crown':
      return (
        <svg {...common}>
          <defs>
            <linearGradient id="crownGrad" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#fff38b" />
              <stop offset="0.55" stopColor="#ffc52d" />
              <stop offset="1" stopColor="#ee8d11" />
            </linearGradient>
          </defs>
          <path d="M26 46L22 15L42 30L57 8L73 29L93 14L88 47Z" fill="url(#crownGrad)" stroke="#a26410" strokeWidth="3" strokeLinejoin="round" />
          <path d="M28 45C47 41 68 41 87 46L86 55C67 51 47 51 29 55Z" fill="#ffe275" stroke="#a26410" strokeWidth="2.6" strokeLinejoin="round" />
          <circle cx="24" cy="15" r="5" fill="#fff1a0" stroke="#a26410" strokeWidth="2.2" />
          <circle cx="57" cy="10" r="5.5" fill="#fff1a0" stroke="#a26410" strokeWidth="2.2" />
          <circle cx="91" cy="14" r="5" fill="#fff1a0" stroke="#a26410" strokeWidth="2.2" />
          <circle cx="57" cy="43" r="4.2" fill="#ff5252" stroke="#a12c2c" strokeWidth="1.8" />
          <circle cx="39" cy="45" r="3.2" fill="#59d9ff" stroke="#237b9c" strokeWidth="1.6" />
          <circle cx="76" cy="45" r="3.2" fill="#59d9ff" stroke="#237b9c" strokeWidth="1.6" />
        </svg>
      );
    default:
      return null;
  }
}

export function GoosePortrait({ gooseId, className = '', locked = false, alt }: GoosePortraitProps) {
  const { pack } = useSkin();
  const character = getCharacter(gooseId, pack);
  if (pack === 'panpan') {
    return (
      <PanpanPortrait
        character={character}
        className={className}
        locked={locked}
        alt={alt}
      />
    );
  }
  const goose = GOOSE_BY_ID[character.id] ?? GOOSE_BY_ID.snow;
  const src = assetUrl(`assets/geese/${goose.id}.png`);
  return (
    <span
      className={`goose-portrait ${locked ? 'is-locked' : ''} ${className}`}
      style={{ ['--goose-accent' as string]: goose.accent }}
      data-pack="classic"
      data-skin={goose.id}
      role={locked ? undefined : 'img'}
      aria-label={locked ? undefined : (alt ?? goose.name)}
      aria-hidden={locked ? true : undefined}
    >
      <img src={src} alt="" draggable={false} loading="lazy" />
      {!locked && <Accessory kind={goose.accessory} />}
    </span>
  );
}
