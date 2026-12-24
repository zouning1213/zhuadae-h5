import { Lock, X } from 'lucide-react';
import { useState } from 'react';
import { GEESE, GOOSE_BY_ID, type GooseDef } from '../game/geese';
import { SCENES } from '../game/levels';
import {
  collectedGeese,
  totalStars,
  type Progress,
} from '../game/progress';
import { useEscape } from '../hooks/useEscape';
import { GoosePortrait } from './GoosePortrait';

interface CollectionOverlayProps {
  progress: Progress;
  onClose: () => void;
}

function unlockHint(goose: GooseDef, progress: Progress): string {
  const unlock = goose.unlock;
  if (unlock.kind === 'starter') return '初始伙伴';
  if (unlock.kind === 'scene') {
    const scene = SCENES.find((item) => item.index === unlock.sceneIndex);
    return `通关${scene?.name ?? '场景'}第 2 关`;
  }
  const needed = unlock.stars;
  return `集齐 ${needed} 颗星（${Math.min(totalStars(progress), needed)}/${needed}）`;
}

export function CollectionOverlay({ progress, onClose }: CollectionOverlayProps) {
  useEscape(onClose);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const unlocked = collectedGeese(progress);
  const unlockedSet = new Set(unlocked);
  const selected = selectedId ? GOOSE_BY_ID[selectedId] : null;

  return (
    <div className="overlay collection-overlay" role="dialog" aria-modal="true" aria-label="大鹅收集册">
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
              已收集 <b>{unlocked.length}</b>/{GEESE.length}
            </span>
            <div className="collection-progress" aria-hidden="true">
              <span style={{ width: `${(unlocked.length / GEESE.length) * 100}%` }} />
            </div>
          </div>

          <div className="stamp-grid">
            {GEESE.map((goose) => {
              const isUnlocked = unlockedSet.has(goose.id);
              const isSelected = selectedId === goose.id;
              return (
                <button
                  key={goose.id}
                  type="button"
                  className={`stamp-card ${isUnlocked ? 'is-unlocked' : 'is-locked'} ${
                    isSelected ? 'is-selected' : ''
                  }`}
                  style={{ ['--goose-accent' as string]: goose.accent }}
                  onClick={() => isUnlocked && setSelectedId(goose.id)}
                  aria-label={
                    isUnlocked
                      ? `${goose.name}，${goose.tagline}`
                      : `未解锁：${unlockHint(goose, progress)}`
                  }
                  title={isUnlocked ? goose.tagline : unlockHint(goose, progress)}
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
                    <strong>{isUnlocked ? goose.name : '？？？'}</strong>
                    <small>{isUnlocked ? goose.rarity : unlockHint(goose, progress)}</small>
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
