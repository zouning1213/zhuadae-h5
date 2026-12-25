import {
  BookOpen,
  ChevronRight,
  Clock,
  Heart,
  Play,
  RotateCcw,
  Settings,
  Sparkles,
  Star,
} from 'lucide-react';
import type { LevelConfig, SceneConfig } from '../game/levels';
import { getCharacter } from '../game/skins';
import type { LoseReason, WinResult } from '../game/types';
import { useSkin } from '../hooks/useSkin';
import { formatNumber, formatTime } from '../lib/format';
import { GoosePortrait } from './GoosePortrait';

const CONFETTI_COLORS = ['#ffcb3d', '#ff6b5e', '#53c7ff', '#7ad466', '#ff9ec8', '#a687ff'];

function Confetti({ active }: { active: boolean }) {
  if (!active) return null;
  return (
    <div className="win-confetti" aria-hidden="true">
      {Array.from({ length: 28 }, (_, index) => {
        const seed = Math.sin(index * 12.9898 + 4.1414) * 43758.5453;
        const rand = seed - Math.floor(seed);
        const seed2 = Math.sin(index * 78.233 + 1.234) * 12345.678;
        const rand2 = seed2 - Math.floor(seed2);
        return (
          <i
            key={index}
            style={{
              ['--x' as string]: `${4 + rand * 92}%`,
              ['--delay' as string]: `${rand2 * 0.5}s`,
              ['--dur' as string]: `${2.1 + rand2 * 1.5}s`,
              ['--rot' as string]: `${180 + rand * 720}deg`,
              ['--drift' as string]: `${(rand - 0.5) * 110}px`,
              ['--color' as string]: CONFETTI_COLORS[index % CONFETTI_COLORS.length],
              ['--w' as string]: `${5 + rand2 * 5}px`,
              ['--h' as string]: `${9 + rand * 8}px`,
            }}
          />
        );
      })}
    </div>
  );
}

interface WinModalProps {
  level: LevelConfig;
  scene: SceneConfig;
  result: WinResult;
  newGooseIds: string[];
  nextLevel: LevelConfig | null;
  reduceMotion: boolean;
  onNext: () => void;
  onReplay: () => void;
  onHome: () => void;
}

export function WinModal({
  level,
  scene,
  result,
  newGooseIds,
  nextLevel,
  reduceMotion,
  onNext,
  onReplay,
  onHome,
}: WinModalProps) {
  const { pack } = useSkin();
  const showcaseId =
    newGooseIds.find((id) => id === scene.rewardGoose) ??
    newGooseIds[0] ??
    level.rewardGoose ??
    'snow';
  const showcase = getCharacter(showcaseId, pack);
  const isNew = newGooseIds.includes(showcase.id);
  const extraUnlocks = newGooseIds
    .filter((id) => id !== showcase.id)
    .map((id) => getCharacter(id, pack));
  const starterName = getCharacter('snow', pack).name;
  const caption = isNew
    ? showcase.id === scene.rewardGoose
      ? pack === 'panpan'
        ? `解锁场景限定造型 · ${showcase.name}`
        : `解锁场景限定大鹅 · ${showcase.name}`
      : pack === 'panpan'
        ? `达成成就 · 解锁新造型「${showcase.name}」`
        : `达成成就 · 解锁新图鉴「${showcase.name}」`
    : showcase.id === scene.rewardGoose
      ? pack === 'panpan'
        ? `场景限定造型 · ${showcase.name}已收入衣橱`
        : `场景限定大鹅 · ${showcase.name}已收入图鉴`
      : `${starterName}为你的精彩表现鼓掌`;
  const message =
    result.stars >= 3
      ? pack === 'panpan'
        ? '完美通关！盼盼对你的手速心服口服。'
        : '完美通关！大鹅对你的手速心服口服。'
      : result.stars === 2
        ? '漂亮！再快一点就能拿满三星。'
        : pack === 'panpan'
          ? '有惊无险，盼盼造型还是被你点亮啦！'
          : '有惊无险，大鹅还是被你抱走啦！';
  const primaryGoesHome = !nextLevel;

  return (
    <div
      className={`modal-overlay result-overlay win-overlay ${reduceMotion ? 'reduce-motion' : ''}`}
      role="dialog"
      aria-modal="true"
      aria-label="通关成功"
    >
      <Confetti active={!reduceMotion} />
      <div className="result-card win-card">
        <div className="win-rays" aria-hidden="true" />
        <p className="result-kicker">
          第 {level.id} 关 · {level.name}
        </p>
        <h2 className="result-title">
          {pack === 'panpan' ? '抓到盼盼啦！' : '抓到大鹅啦！'}
        </h2>

        <div className="win-goose-stage">
          <span className="win-goose-disc" aria-hidden="true" />
          <span className="win-goose-spark win-spark-a" aria-hidden="true">✦</span>
          <span className="win-goose-spark win-spark-b" aria-hidden="true">✦</span>
          <span className="win-goose-spark win-spark-c" aria-hidden="true">✦</span>
          <GoosePortrait gooseId={showcase.id} className="win-goose" />
        </div>
        <div className={`win-goose-label ${isNew ? 'is-new' : ''}`}>
          {isNew && <Sparkles size={14} />}
          {caption}
        </div>
        {extraUnlocks.length > 0 && (
          <div className="win-extra-unlocks">
            {extraUnlocks.map((goose) => (
              <span key={goose.id} className="win-extra-chip">
                <GoosePortrait gooseId={goose.id} />
                额外解锁 · {goose.name}
              </span>
            ))}
          </div>
        )}

        <div className="win-stars" aria-label={`本关获得 ${result.stars} 颗星，共 3 颗`}>
          {[1, 2, 3].map((index) => (
            <Star
              key={index}
              size={38}
              strokeWidth={2.2}
              className={index <= result.stars ? 'is-on' : ''}
              fill={index <= result.stars ? 'currentColor' : 'none'}
              style={{ animationDelay: `${0.12 + index * 0.12}s` }}
            />
          ))}
        </div>
        <p className="win-message">{message}</p>

        <div className="result-stats win-stats">
          <div>
            <small>本关得分</small>
            <b>{formatNumber(result.score)}</b>
          </div>
          <div>
            <small>通关用时</small>
            <b>{formatTime(result.elapsed)}</b>
          </div>
          <div>
            <small>剩余时间</small>
            <b>{formatTime(result.timeLeft)}</b>
          </div>
        </div>

        <button
          type="button"
          className="btn-next"
          onClick={primaryGoesHome ? onHome : onNext}
        >
          {primaryGoesHome ? (
            pack === 'panpan' ? '回到盼盼小屋' : '回到鹅村'
          ) : (
            <>
              下一关 · {nextLevel?.name}
              <ChevronRight size={21} strokeWidth={3} />
            </>
          )}
        </button>
        <div className="result-secondary">
          {!primaryGoesHome && (
            <button type="button" className="btn-soft" onClick={onHome}>
              返回大厅
            </button>
          )}
          <button type="button" className="btn-soft" onClick={onReplay}>
            <RotateCcw size={15} />
            再抓一次
          </button>
        </div>
      </div>
    </div>
  );
}

interface LoseModalProps {
  level: LevelConfig;
  scene: SceneConfig;
  clearedCount: number;
  reason: LoseReason;
  reviveUsed: boolean;
  reduceMotion: boolean;
  onRevive: () => void;
  onRetry: () => void;
  onHome: () => void;
}

export function LoseModal({
  level,
  scene,
  clearedCount,
  reason,
  reviveUsed,
  reduceMotion,
  onRevive,
  onRetry,
  onHome,
}: LoseModalProps) {
  const { pack } = useSkin();
  const title = reason === 'time' ? '时间到啦！' : '卡槽塞满啦！';
  const tip =
    reason === 'time'
      ? '小技巧：先扫一眼顶层，把能直接三消的物品优先点掉；拿不准就长按透视，再用颠锅把同款翻上来。'
      : '小技巧：尽量留 2～3 个空格，别让卡槽里堆满各不相同的物品；卡住时用「凑齐」或「移出」救场。';
  const percent = Math.round((clearedCount / Math.max(1, level.totalItems)) * 100);

  return (
    <div
      className={`modal-overlay result-overlay lose-overlay ${reduceMotion ? 'reduce-motion' : ''}`}
      role="dialog"
      aria-modal="true"
      aria-label="本局失败"
    >
      <div className="result-card lose-card">
        <p className="result-kicker lose-kicker">
          第 {level.id} 关 · {level.name}
        </p>
        <h2 className="result-title lose-title">{title}</h2>

        <div className="lose-goose-stage">
          <span className="lose-cloud" aria-hidden="true" />
          <GoosePortrait gooseId={scene.rewardGoose} className="lose-goose" />
          <span className="lose-bubble">
            {pack === 'panpan' ? '哼！下次再来点亮我吧～' : '嘎！下次再来抓我呀～'}
          </span>
        </div>

        <div className="lose-stats">
          <div>
            <small>本关进度</small>
            <b>{percent}%</b>
          </div>
          <div>
            <small>已消除物品</small>
            <b>
              {clearedCount}
              <em>/{level.totalItems}</em>
            </b>
          </div>
        </div>

        <p className="lose-tip">{tip}</p>

        {!reviveUsed ? (
          <button type="button" className="btn-revive" onClick={onRevive}>
            <span className="btn-revive-icon">
              <Heart size={22} fill="currentColor" />
            </span>
            <span className="btn-revive-copy">
              <strong>复活继续</strong>
              <small>{reason === 'time' ? '增加 40 秒，继续本局' : '清出 3 格并加时，继续本局'}</small>
            </span>
            <em>每局 1 次</em>
          </button>
        ) : (
          <div className="revive-used-note">本局已使用过复活，调整一下策略再战吧～</div>
        )}

        <div className="lose-actions">
          {reviveUsed ? (
            <button type="button" className="btn-next lose-retry-primary" onClick={onRetry}>
              <RotateCcw size={18} />
              重新挑战
            </button>
          ) : (
            <button type="button" className="btn-soft lose-retry-soft" onClick={onRetry}>
              <RotateCcw size={16} />
              重新挑战
            </button>
          )}
          <button
            type="button"
            className={reviveUsed ? 'btn-soft' : 'btn-soft lose-home-soft'}
            onClick={onHome}
          >
            返回大厅
          </button>
        </div>
      </div>
    </div>
  );
}

interface PauseModalProps {
  level: LevelConfig;
  timeLeft: number;
  clearedCount: number;
  onResume: () => void;
  onHelp: () => void;
  onSettings: () => void;
  onRestart: () => void;
  onHome: () => void;
}

export function PauseModal({
  level,
  timeLeft,
  clearedCount,
  onResume,
  onHelp,
  onSettings,
  onRestart,
  onHome,
}: PauseModalProps) {
  const { pack, activeSkinId } = useSkin();
  return (
    <div className="modal-overlay pause-overlay" role="dialog" aria-modal="true" aria-label="游戏暂停">
      <div className="pause-card">
        <div className="pause-goose">
          <GoosePortrait gooseId={activeSkinId} />
        </div>
        <h2>休息一下</h2>
        <p className="pause-sub">
          第 {level.id} 关 · {level.name}
        </p>
        <div className="pause-stats">
          <span>
            <Clock size={15} />
            {formatTime(timeLeft)}
          </span>
          <span>
            已消除 {clearedCount}/{level.totalItems}
          </span>
        </div>
        <button type="button" className="btn-primary pause-resume" onClick={onResume}>
          <Play size={19} fill="currentColor" />
          {pack === 'panpan' ? '继续抓盼盼' : '继续抓大鹅'}
        </button>
        <div className="pause-grid">
          <button type="button" className="pause-tool" onClick={onHelp}>
            <BookOpen size={19} />
            玩法说明
          </button>
          <button type="button" className="pause-tool" onClick={onSettings}>
            <Settings size={19} />
            设置
          </button>
        </div>
        <div className="pause-links">
          <button type="button" onClick={onRestart}>
            重新开始
          </button>
          <i aria-hidden="true">·</i>
          <button type="button" onClick={onHome}>
            返回大厅
          </button>
        </div>
        <small className="pause-note">休息时倒计时已暂停，返回大厅后本局进度不保留</small>
      </div>
    </div>
  );
}
