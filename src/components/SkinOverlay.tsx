import { Check, Lock, Palette, Sparkles, Star, X } from 'lucide-react';
import { useState } from 'react';
import { GEESE } from '../game/geese';
import {
  activeSkinFor,
  isGooseUnlocked,
  type Progress,
} from '../game/progress';
import {
  SKIN_PACKS,
  SKIN_PACK_LIST,
  characterUnlockHint,
  getCharacter,
  type SkinPack,
} from '../game/skins';
import { useEscape } from '../hooks/useEscape';
import { SkinContext } from '../hooks/useSkin';
import { GoosePortrait } from './GoosePortrait';

interface SkinOverlayProps {
  progress: Progress;
  onClose: () => void;
  onSelectPack: (pack: SkinPack) => void;
  onSelectActive: (skinId: string) => void;
}

export function SkinOverlay({
  progress,
  onClose,
  onSelectPack,
  onSelectActive,
}: SkinOverlayProps) {
  useEscape(onClose);
  const [notice, setNotice] = useState<string | null>(null);
  const pack = progress.skinPack;
  const packInfo = SKIN_PACKS[pack];
  const activeId = activeSkinFor(progress);
  const activeCharacter = getCharacter(activeId, pack);
  const unlockedCount = GEESE.filter((goose) => isGooseUnlocked(progress, goose.id)).length;

  function handlePick(characterId: string) {
    const character = getCharacter(characterId, pack);
    if (!isGooseUnlocked(progress, characterId)) {
      setNotice(`「${character.name}」尚未点亮：${characterUnlockHint(characterId, pack, progress)}`);
      return;
    }
    onSelectActive(characterId);
    setNotice(`已换上「${character.name}」作为看板角色～`);
  }

  return (
    <div className="overlay skin-overlay" role="dialog" aria-modal="true" aria-label="换肤衣橱">
      <div className="skin-panel">
        <header className="skin-head">
          <div>
            <span className="sheet-kicker">SKIN STUDIO · 个性换肤</span>
            <h2>换肤衣橱</h2>
          </div>
          <button type="button" className="sheet-close" onClick={onClose} aria-label="关闭换肤">
            <X size={21} strokeWidth={3} />
          </button>
        </header>

        <div className="skin-body">
          <div className="skin-packs" role="radiogroup" aria-label="皮肤包">
            {SKIN_PACK_LIST.map((item) => {
              const selected = item.id === pack;
              return (
                <button
                  key={item.id}
                  type="button"
                  role="radio"
                  aria-checked={selected}
                  aria-label={`${item.name}，${item.subtitle}${selected ? '，使用中' : ''}`}
                  className={`skin-pack-card ${selected ? 'is-selected' : ''}`}
                  style={{
                    ['--pack-accent' as string]: item.accent,
                    ['--pack-accent2' as string]: item.accent2,
                  }}
                  onClick={() => {
                    onSelectPack(item.id);
                    setNotice(null);
                  }}
                >
                  <span className="skin-pack-preview" aria-hidden="true">
                    <SkinContext.Provider value={{ pack: item.id, activeSkinId: activeId }}>
                      <GoosePortrait gooseId={activeId} />
                    </SkinContext.Provider>
                  </span>
                  <span className="skin-pack-copy">
                    <strong>{item.name}</strong>
                    <small>{item.subtitle}</small>
                  </span>
                  <span className="skin-pack-badge">{selected ? '使用中' : item.badge}</span>
                  {selected && (
                    <span className="skin-pack-check" aria-hidden="true">
                      <Check size={12} strokeWidth={3.6} />
                    </span>
                  )}
                </button>
              );
            })}
          </div>

          <section
            className="skin-showcase"
            style={{
              ['--show-accent' as string]: activeCharacter.accent,
              ['--show-accent2' as string]: activeCharacter.accent2,
            }}
            aria-label={`当前看板：${activeCharacter.name}`}
          >
            <span className="skin-showcase-glow" aria-hidden="true" />
            <Sparkles className="skin-showcase-spark sk-spark-a" size={18} aria-hidden="true" />
            <Sparkles className="skin-showcase-spark sk-spark-b" size={14} aria-hidden="true" />
            <div className="skin-showcase-art">
              <GoosePortrait gooseId={activeId} className="skin-showcase-portrait" />
            </div>
            <div className="skin-showcase-copy">
              <span className="skin-showcase-kicker">
                <Palette size={12} />
                当前看板 · {packInfo.name}
              </span>
              <h3>{activeCharacter.name}</h3>
              <p>{activeCharacter.tagline}</p>
              <span className="skin-showcase-meta">
                <Star size={12} fill="currentColor" />
                已点亮 {unlockedCount}/{GEESE.length} 款{packInfo.shortName}造型
              </span>
            </div>
          </section>

          <div className="skin-grid-head">
            <strong>选择看板造型</strong>
            <span>点击已点亮的造型，首页和暂停页会立即换肤</span>
          </div>

          <div className="skin-grid" role="group" aria-label="可选看板造型">
            {GEESE.map((goose) => {
              const character = getCharacter(goose.id, pack);
              const unlocked = isGooseUnlocked(progress, goose.id);
              const selected = activeId === goose.id;
              return (
                <button
                  key={goose.id}
                  type="button"
                  className={`skin-look-card ${unlocked ? 'is-unlocked' : 'is-locked'} ${
                    selected ? 'is-active' : ''
                  }`}
                  style={{
                    ['--look-accent' as string]: character.accent,
                    ['--look-accent2' as string]: character.accent2,
                  }}
                  aria-pressed={selected}
                  aria-label={`${unlocked ? character.name : '未解锁造型'}，${
                    unlocked ? (selected ? '当前看板' : '点击设为看板') : characterUnlockHint(goose.id, pack, progress)
                  }`}
                  onClick={() => handlePick(goose.id)}
                  data-skin-id={goose.id}
                >
                  <span className="skin-look-art">
                    <span className="skin-look-art-bg" aria-hidden="true" />
                    <GoosePortrait gooseId={goose.id} locked={!unlocked} className="skin-look-portrait" />
                    {selected && (
                      <span className="skin-look-badge">
                        <Check size={9} strokeWidth={3.6} />
                        看板
                      </span>
                    )}
                    {!unlocked && (
                      <span className="skin-look-lock" aria-hidden="true">
                        <Lock size={11} strokeWidth={3} />
                      </span>
                    )}
                  </span>
                  <strong>{unlocked ? character.name : '等待点亮'}</strong>
                  <small>{unlocked ? character.rarity : characterUnlockHint(goose.id, pack, progress)}</small>
                </button>
              );
            })}
          </div>

          <p className={`skin-note ${notice ? 'has-notice' : ''}`} role="status" aria-live="polite">
            {notice ??
              (pack === 'panpan'
                ? '照片已做裁切、去界面元素、校色与贴纸化处理；5 款星耀造型由原照片二创合成；果园篇 12 种水果牌面已同步换成盼盼照片牌。'
                : '经典鹅村皮肤保留 3D 大鹅、场景限定造型与 3D 水果牌面，点击上方可随时切回盼盼限定。')}
          </p>
        </div>
      </div>
    </div>
  );
}
