import {
  BookOpen,
  ChevronRight,
  Compass,
  Feather,
  Map as MapIcon,
  Palette,
  Play,
  Settings,
  Sparkles,
  Star,
  Trophy,
  Volume2,
  VolumeX,
} from 'lucide-react';
import { LEVELS, sceneOfLevel } from '../game/levels';
import {
  activeSkinFor,
  clearedLevelsCount,
  collectedGeese,
  isLevelCompleted,
  nextRecommendedLevel,
  playerLevel,
  totalStars,
  type Progress,
} from '../game/progress';
import { characterNoun, getCharacter } from '../game/skins';
import { tileFaceSrc } from '../game/tiles';
import { useSkin } from '../hooks/useSkin';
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
  onOpenSkins: () => void;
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
  { type: 'lemon', left: '63%', top: '24%', width: '27%', rot: '16deg', z: 4 },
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
  onOpenSkins,
  onToggleSound,
}: HomeScreenProps) {
  const { pack } = useSkin();
  const recommended = nextRecommendedLevel(progress);
  const scene = sceneOfLevel(recommended);
  const stars = totalStars(progress);
  const collected = collectedGeese(progress).length;
  const allCleared = clearedLevelsCount(progress) === LEVELS.length;
  const maxStars = LEVELS.length * 3;
  const lv = playerLevel(progress);
  const nextIncomplete = !isLevelCompleted(progress, recommended.id);
  const activeLookId = activeSkinFor(progress);
  const activeLook = getCharacter(activeLookId, pack);
  const noun = characterNoun(pack);

  return (
    <div className="screen home-screen">
      <HomeScenery />
      <div className="home-content">
        <header className="home-topbar">
          <div className="player-chip">
            <span className="player-avatar">
              <GoosePortrait gooseId={activeLookId} />
            </span>
            <span className="player-meta">
              <strong>{pack === 'panpan' ? '盼庄小队长' : '鹅村小队长'}</strong>
              <small>Lv.{lv} · 已抓 {progress.totalCaught} 只{noun}</small>
            </span>
          </div>
          <div className="topbar-actions">
            <button
              type="button"
              className="round-icon-btn round-icon-skin"
              onClick={onOpenSkins}
              aria-label="换肤"
              title="换肤衣橱"
            >
              <Palette size={19} />
              <span className="skin-fab-dot" aria-hidden="true" />
            </button>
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

        <section className="home-hero-copy" aria-label="抓盼盼">
          <Logo className="home-logo" />
          <p className="home-tagline">
            <Sparkles size={14} aria-hidden="true" />
            万物皆可消 · 三消抓盼盼
            <Sparkles size={14} aria-hidden="true" />
          </p>
        </section>

        <section className="home-stage">
          <div className="hero-sun-disc" aria-hidden="true" />
          <span className="hero-float hero-float-a" aria-hidden="true">
            <img src={tileFaceSrc('strawberry', pack, 'orchard')} alt="" draggable={false} />
          </span>
          <span className="hero-float hero-float-b" aria-hidden="true">
            <img src={tileFaceSrc('kiwi_fruit', pack, 'orchard')} alt="" draggable={false} />
          </span>

          <div
            className={`hero-goose ${pack === 'panpan' ? 'is-panpan' : 'is-classic'}`}
            style={{ ['--hero-accent' as string]: activeLook.accent }}
          >
            <span className="hero-goose-glow" aria-hidden="true" />
            <GoosePortrait
              gooseId={activeLookId}
              className="hero-character"
              alt={`${activeLook.name}，当前看板造型`}
            />
            <span className="hero-goose-name">{activeLook.name}</span>
            <button
              type="button"
              className="hero-skin-btn"
              onClick={onOpenSkins}
              aria-label={`换肤，当前看板${activeLook.name}`}
            >
              <Palette size={12} strokeWidth={2.8} />
              换肤
            </button>
          </div>

          <div className="hero-table" aria-hidden="true">
            <div className="hero-table-wood" />
            <div className="hero-cloth" />
            <div className="hero-plate">
              <div className="hero-plate-inner">
                {HERO_ITEMS.map((item) => (
                  <img
                    key={item.type}
                    src={tileFaceSrc(item.type, pack, 'orchard')}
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

          <div className="hero-bubble hero-bubble-left" aria-hidden="true">
            <span className="bubble-icon">3</span>
            <span>
              三个一样
              <br />
              通通消掉！
            </span>
          </div>
          <div className="hero-bubble hero-bubble-right" aria-hidden="true">
            <span>{pack === 'panpan' ? '嗨！今天抓到我了吗？' : '嘎！今天抓谁？'}</span>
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
                <em>{pack === 'panpan' ? '盼盼图鉴' : '大鹅图鉴'}</em>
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
                <em>累计抓{noun}</em>
              </span>
            </div>
          </div>

          <button type="button" className="btn-play" onClick={onStart}>
            <span className="btn-play-icon">
              <Play size={25} fill="currentColor" strokeWidth={2.6} />
            </span>
            <span className="btn-play-copy">
              <strong>{allCleared ? '再抓一轮' : `开始抓${noun}`}</strong>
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
