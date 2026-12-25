import { Lock, X } from 'lucide-react';
import { useState } from 'react';
import { GEESE } from '../game/geese';
import { collectedGeese, type Progress } from '../game/progress';
import { characterUnlockHint, getCharacter } from '../game/skins';
import { useEscape } from '../hooks/useEscape';
import { useSkin } from '../hooks/useSkin';
import { GoosePortrait } from './GoosePortrait';

interface CollectionOverlayProps {
  progress: Progress;
  onClose: () => void;
}

export function CollectionOverlay({ progress, onClose }: CollectionOverlayProps) {
  useEscape(onClose);
  const { pack } = useSkin();
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const unlocked = collectedGeese(progress);
  const unlockedSet = new Set(unlocked);
  const selected = selectedId ? getCharacter(selectedId, pack) : null;
  const collectionTitle = pack === 'panpan' ? '盼盼图鉴' : '大鹅图鉴';

  return (
    <div
      className="overlay collection-overlay"
      role="dialog"
      aria-modal="true"
      aria-label={`${collectionTitle}收集册`}
    >
      <div className="clipboard">
        <div className="clipboard-clip" aria-hidden="true">
          <span />
        </div>
        <div className="clipboard-banner">收集</div>
        <button type="button" className="clipboard-close" onClick={onClose} aria-label="关闭收集册">
          <X size={22} strokeWidth={3.4} />
        </button>

        <div className="clipboard-paper">
          <div className="collection-stats">
            <span className="collection-stats-title">
              已点亮 <b>{unlocked.length}</b>/{GEESE.length}
            </span>
            <div className="collection-progress" aria-hidden="true">
              <span style={{ width: `${(unlocked.length / GEESE.length) * 100}%` }} />
            </div>
          </div>

          <div className="stamp-grid">
            {GEESE.map((goose) => {
              const character = getCharacter(goose.id, pack);
              const isUnlocked = unlockedSet.has(goose.id);
              const isSelected = selectedId === goose.id;
              const hint = characterUnlockHint(goose.id, pack, progress);
              return (
                <button
                  key={goose.id}
                  type="button"
                  className={`stamp-card ${isUnlocked ? 'is-unlocked' : 'is-locked'} ${
                    isSelected ? 'is-selected' : ''
                  }`}
                  style={{
                    ['--goose-accent' as string]: character.accent,
                    ['--goose-accent2' as string]: character.accent2,
                  }}
                  onClick={() => isUnlocked && setSelectedId(goose.id)}
                  aria-label={
                    isUnlocked ? `${character.name}，${character.tagline}` : `未解锁：${hint}`
                  }
                  title={isUnlocked ? character.tagline : hint}
                  data-goose={goose.id}
                >
                  <span className="stamp-inner">
                    <span className="stamp-art">
                      <span className="stamp-halo" aria-hidden="true" />
                      <GoosePortrait gooseId={goose.id} locked={!isUnlocked} className="stamp-goose" />
                      {!isUnlocked && (
                        <span className="stamp-lock" aria-hidden="true">
                          <Lock size={12} strokeWidth={3} />
                        </span>
                      )}
                    </span>
                    <strong>{isUnlocked ? character.name : '？？？'}</strong>
                    <small>{isUnlocked ? character.rarity : hint}</small>
                  </span>
                </button>
              );
            })}
          </div>

          <div className="collection-foot">
            {selected ? (
              <>
                <GoosePortrait gooseId={selected.id} className="collection-foot-goose" />
                <p>
                  <b>{selected.name}</b>
                  {selected.tagline}
                </p>
              </>
            ) : pack === 'panpan' ? (
              <p>
                通关限定关卡点亮场景造型，攒星星还能解锁星耀款。集齐全部 {GEESE.length} 款盼盼造型，点亮整套换肤衣橱！
              </p>
            ) : (
              <p>
                通关限定关卡收集场景大鹅，攒星星还能解锁隐藏款。集齐全部 {GEESE.length} 只，成为真正的鹅王！
              </p>
            )}
          </div>
        </div>

      </div>
    </div>
  );
}
