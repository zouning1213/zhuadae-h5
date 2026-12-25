import { ArrowLeft, Lock, Play, Star } from 'lucide-react';
import { LEVELS, SCENES, sceneLevels } from '../game/levels';
import {
  isGooseUnlocked,
  isLevelCompleted,
  isLevelUnlocked,
  nextRecommendedLevel,
  recordFor,
  starsForScene,
  totalStars,
  type Progress,
} from '../game/progress';
import { getCharacter } from '../game/skins';
import { tileFaceSrc } from '../game/tiles';
import { useSkin } from '../hooks/useSkin';
import { formatTime } from '../lib/format';
import { GoosePortrait } from './GoosePortrait';

interface LevelSelectProps {
  progress: Progress;
  onBack: () => void;
  onPick: (levelId: string) => void;
}

export function LevelSelect({ progress, onBack, onPick }: LevelSelectProps) {
  const { pack } = useSkin();
  const stars = totalStars(progress);
  const maxStars = LEVELS.length * 3;
  const recommended = nextRecommendedLevel(progress);
  const firstIncomplete = LEVELS.find((level) => !isLevelCompleted(progress, level.id));
  const recommendedId = firstIncomplete?.id ?? recommended.id;

  return (
    <div className="screen levels-screen">
      <div className="levels-sky" aria-hidden="true">
        <span className="levels-cloud levels-cloud-a" />
        <span className="levels-cloud levels-cloud-b" />
        <span className="levels-cloud levels-cloud-c" />
        <span className="levels-hill levels-hill-a" />
        <span className="levels-hill levels-hill-b" />
      </div>
      <header className="levels-header">
        <button type="button" className="back-btn" onClick={onBack} aria-label="返回大厅">
          <ArrowLeft size={22} strokeWidth={3} />
        </button>
        <div className="levels-title">
          <h1>选关地图</h1>
          <p>六大主题 · 十二道美味关卡</p>
        </div>
        <div className="levels-star-pill" aria-label={`已获得 ${stars} 颗星，共 ${maxStars} 颗`}>
          <Star size={16} fill="currentColor" />
          <b>{stars}</b>
          <span>/{maxStars}</span>
        </div>
      </header>

      <div className="levels-scroll">
        {SCENES.map((scene) => {
          const [first, second] = sceneLevels(scene.index);
          const sceneStars = starsForScene(progress, scene.index);
          const allLocked = !isLevelUnlocked(progress, first);
          const rewardCharacter = getCharacter(scene.rewardGoose, pack);
          const rewardUnlocked = isGooseUnlocked(progress, scene.rewardGoose);
          return (
            <article
              key={scene.id}
              className={`scene-card ${allLocked ? 'is-locked' : ''}`}
              style={{
                ['--scene-accent' as string]: scene.accent,
                ['--scene-deep' as string]: scene.accentDeep,
                ['--scene-soft' as string]: scene.soft,
              }}
              data-scene={scene.index}
            >
              <div className="scene-card-top">
                <span className="scene-number">0{scene.index}</span>
                <div className="scene-copy">
                  <span className="scene-kicker">
                    {scene.chapter} · {scene.difficulty}
                  </span>
                  <h2>{scene.name}</h2>
                  <p>{scene.tagline}</p>
                  <div className="scene-stars-row">
                    <span className="scene-stars" aria-label={`本场景 ${sceneStars} 颗星`}>
                      {[1, 2, 3, 4, 5, 6].map((index) => (
                        <Star
                          key={index}
                          size={13}
                          strokeWidth={2.4}
                          className={index <= sceneStars ? 'is-on' : ''}
                          fill={index <= sceneStars ? 'currentColor' : 'none'}
                        />
                      ))}
                    </span>
                    <span className="scene-reward-chip">
                      <GoosePortrait
                        gooseId={scene.rewardGoose}
                        locked={!rewardUnlocked}
                        className="scene-reward-goose"
                      />
                      {rewardUnlocked ? '已点亮' : '限定'} · {rewardCharacter.name}
                    </span>
                  </div>
                </div>
                <div className="scene-art" aria-hidden="true">
                  <img className="scene-art-a" src={tileFaceSrc(scene.items[0], pack, scene.id)} alt="" draggable={false} />
                  <img className="scene-art-b" src={tileFaceSrc(scene.items[1], pack, scene.id)} alt="" draggable={false} />
                  <img className="scene-art-c" src={tileFaceSrc(scene.items[2], pack, scene.id)} alt="" draggable={false} />
                </div>
              </div>

              <div className="scene-stages">
                {[first, second].map((level) => {
                  const unlocked = isLevelUnlocked(progress, level);
                  const record = recordFor(progress, level.id);
                  const isNext = recommendedId === level.id && unlocked;
                  return (
                    <button
                      key={level.id}
                      type="button"
                      className={`stage-pill ${isNext ? 'is-next' : ''} ${
                        record?.cleared ? 'is-done' : ''
                      }`}
                      disabled={!unlocked}
                      onClick={() => onPick(level.id)}
                      data-level={level.id}
                    >
                      <span className="stage-num">{level.stage}</span>
                      <span className="stage-info">
                        <strong>{level.name}</strong>
                        <small>
                          {unlocked
                            ? `${level.totalItems} 件 · ${formatTime(level.time)}`
                            : '先完成上一关'}
                        </small>
                      </span>
                      <span className="stage-side">
                        {!unlocked ? (
                          <Lock size={15} />
                        ) : record?.cleared ? (
                          <span className="stage-stars-mini">
                            <Star size={11} fill="currentColor" />
                            {record.stars}
                          </span>
                        ) : (
                          <Play size={15} fill="currentColor" />
                        )}
                      </span>
                      {isNext && <span className="stage-next-tag">推荐</span>}
                    </button>
                  );
                })}
              </div>
            </article>
          );
        })}
        <p className="levels-foot">每一关都可以反复挑战，刷新最佳星级与分数～</p>
      </div>
    </div>
  );
}
