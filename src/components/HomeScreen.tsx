import {
  BookOpen,
  ChevronRight,
  Compass,
  Feather,
  Map as MapIcon,
  Play,
  Settings,
  Sparkles,
  Star,
  Trophy,
  Volume2,
  VolumeX,
} from 'lucide-react';
import { assetUrl, itemSrc } from '../game/items';
import { LEVELS, sceneOfLevel } from '../game/levels';
import {
  clearedLevelsCount,
  collectedGeese,
  isLevelCompleted,
  nextRecommendedLevel,
  playerLevel,
  totalStars,
  type Progress,
} from '../game/progress';
import { GoosePortrait } from './GoosePortrait';
import { HomeScenery } from './HomeScenery';
import { Logo } from './Logo';

interface HomeScreenProps {
  progress: Progress;
  onStart: () => void;
  onOpenLevels: () => void;
  onOpenCollection: () => void;
  onOpenRanking: () => void;
  onOpenHelp: () => void;
  onOpenSettings: () => void;
  onToggleSound: () => void;
}

interface HeroItem {
  type: string;
  left: string;
  top: string;
  width: string;
  rot: string;
  z: number;
}

const HERO_ITEMS: HeroItem[] = [
  { type: 'banana', left: '1%', top: '3%', width: '26%', rot: '-24deg', z: 2 },
  { type: 'cherries', left: '77%', top: '6%', width: '22%', rot: '18deg', z: 2 },
  { type: 'peach', left: '34%', top: '2%', width: '28%', rot: '6deg', z: 3 },
  { type: 'red_apple', left: '5%', top: '30%', width: '28%', rot: '-14deg', z: 4 },
  { type: 'doughnut', left: '63%', top: '24%', width: '27%', rot: '16deg', z: 4 },
  { type: 'pineapple', left: '27%', top: '27%', width: '33%', rot: '-13deg', z: 5 },
  { type: 'tangerine', left: '48%', top: '28%', width: '27%', rot: '8deg', z: 6 },
  { type: 'strawberry', left: '68%', top: '44%', width: '26%', rot: '15deg', z: 7 },
  { type: 'grapes', left: '3%', top: '53%', width: '28%', rot: '-8deg', z: 6 },
  { type: 'watermelon', left: '47%', top: '53%', width: '30%', rot: '11deg', z: 8 },
  { type: 'mango', left: '24%', top: '56%', width: '27%', rot: '24deg', z: 9 },
];

export function HomeScreen({
  progress,
  onStart,
  onOpenLevels,
  onOpenCollection,
  onOpenRanking,
  onOpenHelp,
  onOpenSettings,
  onToggleSound,
}: HomeScreenProps) {
  const recommended = nextRecommendedLevel(progress);
  const scene = sceneOfLevel(recommended);
  const stars = totalStars(progress);
  const collected = collectedGeese(progress).length;
  const allCleared = clearedLevelsCount(progress) === LEVELS.length;
  const maxStars = LEVELS.length * 3;
  const lv = playerLevel(progress);
  const nextIncomplete = !isLevelCompleted(progress, recommended.id);

  return (
    <div className="screen home-screen">
      <HomeScenery />
      <div className="home-content">
        <header className="home-topbar">
          <div className="player-chip">
            <span className="player-avatar">
              <GoosePortrait gooseId="snow" />
            </span>
            <span className="player-meta">
              <strong>鹅村小队长</strong>
              <small>Lv.{lv} · 已抓 {progress.totalCaught} 只鹅</small>
            </span>
          </div>
          <div className="topbar-actions">
            <button
              type="button"
              className="round-icon-btn"
              onClick={onToggleSound}
              aria-label={progress.sound ? '关闭音效' : '打开音效'}
              title={progress.sound ? '关闭音效' : '打开音效'}
            >
              {progress.sound ? <Volume2 size={19} /> : <VolumeX size={19} />}
            </button>
            <button
              type="button"
              className="round-icon-btn"
              onClick={onOpenSettings}
              aria-label="设置"
              title="设置"
            >
              <Settings size={19} />
            </button>
          </div>
        </header>

        <section className="home-hero-copy" aria-label="抓大鹅">
          <Logo className="home-logo" />
          <p className="home-tagline">
            <Sparkles size={14} aria-hidden="true" />
            万物皆可消 · 三消抓大鹅
            <Sparkles size={14} aria-hidden="true" />
          </p>
        </section>

        <section className="home-stage" aria-hidden="true">
          <div className="hero-sun-disc" />
          <span className="hero-float hero-float-a">
            <img src={itemSrc('strawberry')} alt="" draggable={false} />
          </span>
          <span className="hero-float hero-float-b">
            <img src={itemSrc('doughnut')} alt="" draggable={false} />
          </span>

          <div className="hero-goose">
            <span className="hero-goose-glow" />
            <img src={assetUrl('assets/geese/snow.png')} alt="" draggable={false} />
            <span className="hero-goose-crown" aria-hidden="true">
              <svg viewBox="0 0 110 82">
                <defs>
                  <linearGradient id="heroCrown" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0" stopColor="#fff59a" />
                    <stop offset="0.55" stopColor="#ffc52d" />
                    <stop offset="1" stopColor="#ef8b10" />
                  </linearGradient>
                </defs>
                <path
                  d="M15 64L8 16L35 36L55 4L76 36L102 16L95 64Z"
                  fill="url(#heroCrown)"
                  stroke="#9e5d0d"
                  strokeWidth="5"
                  strokeLinejoin="round"
                />
                <path
                  d="M17 62C38 56 72 56 93 63L92 75C72 69 39 69 19 75Z"
                  fill="#ffe57f"
                  stroke="#9e5d0d"
                  strokeWidth="4.5"
                  strokeLinejoin="round"
                />
                <circle cx="8" cy="17" r="7" fill="#fff2a0" stroke="#9e5d0d" strokeWidth="4" />
                <circle cx="55" cy="5" r="8" fill="#fff2a0" stroke="#9e5d0d" strokeWidth="4" />
                <circle cx="102" cy="17" r="7" fill="#fff2a0" stroke="#9e5d0d" strokeWidth="4" />
                <circle cx="56" cy="59" r="6" fill="#ff5c57" stroke="#9e5d0d" strokeWidth="3" />
                <circle cx="35" cy="62" r="4.4" fill="#65dcff" stroke="#9e5d0d" strokeWidth="2.6" />
                <circle cx="77" cy="62" r="4.4" fill="#65dcff" stroke="#9e5d0d" strokeWidth="2.6" />
              </svg>
            </span>
            <span className="hero-goose-name">大白鹅</span>
          </div>

          <div className="hero-table">
            <div className="hero-table-wood" />
            <div className="hero-cloth" />
            <div className="hero-plate">
              <div className="hero-plate-inner">
                {HERO_ITEMS.map((item) => (
                  <img
                    key={item.type}
                    src={itemSrc(item.type)}
                    alt=""
                    draggable={false}
                    style={{
                      left: item.left,
                      top: item.top,
                      width: item.width,
                      zIndex: item.z,
                      transform: `rotate(${item.rot})`,
                    }}
                  />
                ))}
              </div>
            </div>
          </div>

          <div className="hero-bubble hero-bubble-left">
            <span className="bubble-icon">3</span>
            <span>
              三个一样
              <br />
              通通消掉！
            </span>
          </div>
          <div className="hero-bubble hero-bubble-right">
            <span>嘎！今天抓谁？</span>
          </div>
        </section>

        <section className="home-panel">
          <div className="home-stats">
            <div className="home-stat">
              <span className="stat-medal stat-medal-blue">
                <BookOpen size={16} />
              </span>
              <span>
                <b>{collected}<small>/{12}</small></b>
                <em>大鹅图鉴</em>
              </span>
            </div>
            <div className="home-stat">
              <span className="stat-medal stat-medal-yellow">
                <Star size={16} fill="currentColor" />
              </span>
              <span>
                <b>{stars}<small>/{maxStars}</small></b>
                <em>通关星星</em>
              </span>
            </div>
            <div className="home-stat">
              <span className="stat-medal stat-medal-coral">
                <Feather size={16} />
              </span>
              <span>
                <b>{progress.totalCaught}</b>
                <em>累计抓鹅</em>
              </span>
            </div>
          </div>

          <button type="button" className="btn-play" onClick={onStart}>
            <span className="btn-play-icon">
              <Play size={25} fill="currentColor" strokeWidth={2.6} />
            </span>
            <span className="btn-play-copy">
              <strong>{allCleared ? '再抓一轮' : '开始抓鹅'}</strong>
              <small>
                {nextIncomplete ? (progress.totalCaught > 0 ? '继续' : '') : '重温'}第{' '}
                {recommended.sceneIndex}-{recommended.stage} 关 · {recommended.name}
              </small>
            </span>
            <span className="btn-play-arrow">
              <ChevronRight size={23} strokeWidth={3} />
            </span>
          </button>

          <nav className="home-dock" aria-label="功能入口">
            <button type="button" className="dock-btn" onClick={onOpenLevels}>
              <span className="dock-icon dock-icon-blue">
                <MapIcon size={21} strokeWidth={2.6} />
              </span>
              <span>关卡</span>
            </button>
            <button type="button" className="dock-btn" onClick={onOpenCollection}>
              <span className="dock-icon dock-icon-coral">
                <BookOpen size={21} strokeWidth={2.6} />
              </span>
              <span>收集</span>
            </button>
            <button type="button" className="dock-btn" onClick={onOpenRanking}>
              <span className="dock-icon dock-icon-yellow">
                <Trophy size={21} strokeWidth={2.6} />
              </span>
              <span>排名</span>
            </button>
            <button type="button" className="dock-btn" onClick={onOpenHelp}>
              <span className="dock-icon dock-icon-green">
                <Compass size={21} strokeWidth={2.6} />
              </span>
              <span>玩法</span>
            </button>
          </nav>
          <p className="home-note">
            <span className="note-dot" /> {scene.tagline} · 进度自动保存在本机
          </p>
        </section>
      </div>
    </div>
  );
}
