import {
  Accessibility,
  BookOpen,
  ChevronRight,
  Home,
  Music2,
  Palette,
  RotateCcw,
  Smartphone,
  Volume2,
  X,
} from 'lucide-react';
import { useState } from 'react';
import type { ReactNode } from 'react';
import { PROVINCES, type Progress } from '../game/progress';
import { characterNoun } from '../game/skins';
import { useEscape } from '../hooks/useEscape';
import { useSkin } from '../hooks/useSkin';

type SettingsPatch = Partial<
  Pick<Progress, 'sound' | 'music' | 'haptics' | 'reduceMotion' | 'province'>
>;

interface SettingsOverlayProps {
  progress: Progress;
  onClose: () => void;
  onUpdate: (patch: SettingsPatch) => void;
  onReset: () => void;
  onOpenHelp: () => void;
  onOpenSkins: () => void;
}

interface ToggleRowProps {
  icon: ReactNode;
  iconClass: string;
  title: string;
  description: string;
  checked: boolean;
  onChange: (next: boolean) => void;
}

function ToggleRow({ icon, iconClass, title, description, checked, onChange }: ToggleRowProps) {
  return (
    <div className="setting-row">
      <span className={`setting-icon ${iconClass}`}>{icon}</span>
      <span className="setting-copy">
        <strong>{title}</strong>
        <small>{description}</small>
      </span>
      <button
        type="button"
        role="switch"
        aria-checked={checked}
        aria-label={title}
        className={`toggle ${checked ? 'is-on' : ''}`}
        onClick={() => onChange(!checked)}
      >
        <span className="toggle-knob" />
      </button>
    </div>
  );
}

export function SettingsOverlay({
  progress,
  onClose,
  onUpdate,
  onReset,
  onOpenHelp,
  onOpenSkins,
}: SettingsOverlayProps) {
  useEscape(onClose);
  const [confirmReset, setConfirmReset] = useState(false);
  const { pack } = useSkin();
  const noun = characterNoun(pack);

  return (
    <div className="overlay sheet-overlay" role="dialog" aria-modal="true" aria-label="设置">
      <div className="settings-card">
        <header className="sheet-header">
          <div>
            <span className="sheet-kicker">偏好设置</span>
            <h2>设置</h2>
          </div>
          <button type="button" className="sheet-close" onClick={onClose} aria-label="关闭设置">
            <X size={21} strokeWidth={3} />
          </button>
        </header>

        <div className="settings-body">
          <section className="settings-group">
            <h3>声音与触感</h3>
            <ToggleRow
              icon={<Volume2 size={19} />}
              iconClass="setting-icon-orange"
              title="游戏音效"
              description="点击、消除和胜利提示音"
              checked={progress.sound}
              onChange={(next) => onUpdate({ sound: next })}
            />
            <ToggleRow
              icon={<Music2 size={19} />}
              iconClass="setting-icon-pink"
              title="背景音乐"
              description="轻快悠扬的盼盼小调"
              checked={progress.music}
              onChange={(next) => onUpdate({ music: next })}
            />
            <ToggleRow
              icon={<Smartphone size={19} />}
              iconClass="setting-icon-blue"
              title="震动反馈"
              description="仅支持振动的移动设备"
              checked={progress.haptics}
              onChange={(next) => onUpdate({ haptics: next })}
            />
            <ToggleRow
              icon={<Accessibility size={19} />}
              iconClass="setting-icon-green"
              title="减少动态效果"
              description="降低弹跳、摇晃与粒子动画"
              checked={progress.reduceMotion}
              onChange={(next) => onUpdate({ reduceMotion: next })}
            />
          </section>

          <section className="settings-group">
            <h3>我的家乡</h3>
            <label className="province-row">
              <span className="setting-icon setting-icon-yellow">
                <Home size={19} />
              </span>
              <span className="setting-copy">
                <strong>为家乡加油</strong>
                <small>每次通关都会为这里贡献 1 只{noun}</small>
              </span>
              <select
                value={progress.province}
                onChange={(event) => onUpdate({ province: event.target.value })}
                aria-label="选择家乡省份"
              >
                {PROVINCES.map((province) => (
                  <option key={province} value={province}>
                    {province}
                  </option>
                ))}
              </select>
            </label>
          </section>

          <section className="settings-group">
            <h3>帮助与数据</h3>
            <button type="button" className="setting-link-row" onClick={onOpenSkins}>
              <span className="setting-icon setting-icon-pink">
                <Palette size={19} />
              </span>
              <span className="setting-copy">
                <strong>换肤衣橱</strong>
                <small>切换盼盼限定 / 经典大鹅皮肤包，更换看板造型</small>
              </span>
              <ChevronRight size={18} />
            </button>
            <button type="button" className="setting-link-row" onClick={onOpenHelp}>
              <span className="setting-icon setting-icon-purple">
                <BookOpen size={19} />
              </span>
              <span className="setting-copy">
                <strong>玩法说明</strong>
                <small>卡槽规则、道具、颠锅与透视技巧</small>
              </span>
              <ChevronRight size={18} />
            </button>

            {!confirmReset ? (
              <button
                type="button"
                className="setting-link-row setting-link-danger"
                onClick={() => setConfirmReset(true)}
              >
                <span className="setting-icon setting-icon-gray">
                  <RotateCcw size={19} />
                </span>
                <span className="setting-copy">
                  <strong>重置游戏进度</strong>
                  <small>清空关卡星星、收集图鉴与抓{noun}记录</small>
                </span>
                <ChevronRight size={18} />
              </button>
            ) : (
              <div className="reset-confirm" role="alert">
                <p>
                  确定要清空全部进度吗？
                  <small>关卡记录和已收集的{noun}造型都会被重置，且无法恢复。</small>
                </p>
                <div className="reset-actions">
                  <button type="button" className="btn-soft" onClick={() => setConfirmReset(false)}>
                    再想想
                  </button>
                  <button
                    type="button"
                    className="btn-danger"
                    onClick={() => {
                      onReset();
                      setConfirmReset(false);
                    }}
                  >
                    确认重置
                  </button>
                </div>
              </div>
            )}
          </section>

          <footer className="settings-foot">
            <p>
              <b>抓盼盼 H5</b> · 欢乐消除版 v2.0
            </p>
            <p>
              菜品照片来自{' '}
              <a href="https://www.themealdb.com" target="_blank" rel="noreferrer">
                TheMealDB
              </a>
              （themealdb.com），经圆形裁切与贴纸化处理；经典大鹅基于 Microsoft Fluent Emoji（MIT）改编；盼盼限定造型基于用户提供的照片二创，其余界面、玩法与音效均为本 H5 本地实现。
            </p>
          </footer>
        </div>
      </div>
    </div>
  );
}
