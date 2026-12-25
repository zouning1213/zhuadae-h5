import {
  AlertTriangle,
  Clock,
  Eye,
  Gift,
  Hand,
  MousePointerClick,
  RefreshCw,
  Sparkles,
  Star,
  Trophy,
  X,
} from 'lucide-react';
import { useEscape } from '../hooks/useEscape';
import { useSkin } from '../hooks/useSkin';
import { GoosePortrait } from './GoosePortrait';

interface HelpOverlayProps {
  onClose: () => void;
  tutorial?: boolean;
}

export function HelpOverlay({ onClose, tutorial = false }: HelpOverlayProps) {
  useEscape(onClose);
  const { pack } = useSkin();
  const isPanpan = pack === 'panpan';
  const rules = [
    {
      icon: <MousePointerClick size={21} />,
      tone: 'orange',
      title: '点物品，飞进卡槽',
      text: '点击餐盘里露出的物品，它会飞进下方 7 格卡槽。被压住的物品会变暗，要先拿走上面的。',
    },
    {
      icon: <Sparkles size={21} />,
      tone: 'pink',
      title: '三个相同，自动消除',
      text: isPanpan
        ? '卡槽里凑齐 3 个一模一样的物品就会立刻消除，相同的会自动挨在一起。果园篇的 12 种水果已换成盼盼照片牌，凑齐 3 张相同照片同样消除。'
        : '卡槽里凑齐 3 个一模一样的物品就会立刻消除，相同的会自动挨在一起。',
    },
    {
      icon: <Trophy size={21} />,
      tone: 'yellow',
      title: isPanpan ? '清空全部，点亮盼盼' : '清空全部，抓到大鹅',
      text: isPanpan
        ? '把餐盘和暂存栏全部清空，就能点亮本关限定盼盼造型，还能解锁衣橱新皮肤与家乡贡献。'
        : '把餐盘和暂存栏全部清空，就能把本关限定大鹅抱回家，还能解锁图鉴与家乡贡献。',
    },
    {
      icon: <AlertTriangle size={21} />,
      tone: 'red',
      title: isPanpan ? '七格塞满，盼盼躲起来' : '七格塞满，大鹅溜走',
      text: '卡槽 7 格全被占满又没有凑成三消，本局就失败啦。尽量预留 2～3 个空位。',
    },
  ];

  return (
    <div
      className={`overlay sheet-overlay help-overlay ${tutorial ? 'is-tutorial' : ''}`}
      role="dialog"
      aria-modal="true"
      aria-label="玩法说明"
    >
      <div className="help-card">
        <header className="sheet-header help-header">
          <div>
            <span className="sheet-kicker">
              {tutorial ? '30 秒上手' : isPanpan ? '盼盼秘籍' : '抓鹅秘籍'}
            </span>
            <h2>{tutorial ? (isPanpan ? '怎么抓盼盼？' : '怎么抓大鹅？') : '玩法说明'}</h2>
          </div>
          <button type="button" className="sheet-close" onClick={onClose} aria-label="关闭玩法说明">
            <X size={21} strokeWidth={3} />
          </button>
        </header>

        <div className="help-body">
          <div className="help-hero">
            <span className="help-hero-goose">
              <GoosePortrait gooseId="snow" />
            </span>
            <div>
              <strong>{isPanpan ? '欢迎来到盼盼小屋！' : '欢迎来到鹅村！'}</strong>
              <p>
                规则一句话：
                <b>
                  {isPanpan
                    ? '点物品 → 凑三个 → 清空餐盘 → 点亮盼盼。'
                    : '点物品 → 凑三个 → 清空餐盘 → 抓走大鹅。'}
                </b>
              </p>
            </div>
            <span className="help-hero-badge">轻松上手</span>
          </div>

          <div className="help-rules">
            {rules.map((rule, index) => (
              <div key={rule.title} className={`help-rule help-rule-${rule.tone}`}>
                <span className="help-rule-icon">
                  {rule.icon}
                  <em>{index + 1}</em>
                </span>
                <div>
                  <strong>{rule.title}</strong>
                  <p>{rule.text}</p>
                </div>
              </div>
            ))}
          </div>

          <div className="help-tips">
            <article className="help-tip">
              <span className="help-tip-icon help-tip-eye">
                <Eye size={20} />
              </span>
              <strong>长按透视</strong>
              <p>按住任意物品约半秒，它会放大并浮到最上层，松手后复原，看清再点。</p>
            </article>
            <article className="help-tip">
              <span className="help-tip-icon help-tip-toss">
                <RefreshCw size={20} />
              </span>
              <strong>摇一摇颠锅</strong>
              <p>上下轻晃手机，或点餐盘旁的「颠锅」按钮，同款物品会被翻到最上面。</p>
            </article>
            <article className="help-tip">
              <span className="help-tip-icon help-tip-gift">
                <Gift size={20} />
              </span>
              <strong>三大道具</strong>
              <p>移出：暂存 3 件；凑齐：自动补齐一组；打乱：重排盘面。每局各 2 次。</p>
            </article>
          </div>

          <div className="help-extra">
            <span>
              <Clock size={15} /> 每关有倒计时，卡住时先颠锅或点「凑齐」脱困
            </span>
            <span>
              <Star size={15} fill="currentColor" /> 剩余时间 ≥45% 且未复活得 3 星，≥20% 得 2 星
            </span>
            <span>
              <Hand size={15} /> 手机端：竖屏游玩，轻晃手机可颠锅，用力别太猛
            </span>
          </div>
        </div>

        <footer className="help-footer">
          <button type="button" className="btn-primary help-cta" onClick={onClose}>
            {tutorial
              ? isPanpan
                ? '知道啦，开始抓盼盼！'
                : '知道啦，开始抓鹅！'
              : isPanpan
                ? '学会啦，去抓盼盼'
                : '学会啦，去抓大鹅'}
          </button>
        </footer>
      </div>
    </div>
  );
}
