import { Crown, Flame, Info, Medal, X } from 'lucide-react';
import { useMemo, useState } from 'react';
import { totalStars, type Progress } from '../game/progress';
import { characterNoun } from '../game/skins';
import { useEscape } from '../hooks/useEscape';
import { useSkin } from '../hooks/useSkin';
import { formatNumber } from '../lib/format';
import { GoosePortrait } from './GoosePortrait';

interface RankingOverlayProps {
  progress: Progress;
  onClose: () => void;
}

const PROVINCE_BASE: Array<[string, number]> = [
  ['广东', 24860],
  ['山东', 22615],
  ['江苏', 19820],
  ['浙江', 18902],
  ['河南', 16430],
  ['四川', 15222],
  ['河北', 13408],
  ['湖南', 12156],
  ['安徽', 11029],
  ['福建', 9870],
  ['湖北', 9321],
  ['广西', 8602],
  ['陕西', 7908],
  ['重庆', 7420],
  ['北京', 6888],
  ['上海', 6410],
];

const FRIEND_BASE = [
  { id: 'friend-1', name: '果园扛把子', count: 28, gooseId: 'guoguo', title: '果园大王' },
  { id: 'friend-2', name: '干饭第一名', count: 19, gooseId: 'dachu', title: '深夜食堂常客' },
  { id: 'friend-3', name: '奶茶不加糖', count: 14, gooseId: 'chacha', title: '下午茶达人' },
  { id: 'friend-4', name: '菜园小飞侠', count: 9, gooseId: 'caicai', title: '种菜小能手' },
  { id: 'friend-5', name: '夜宵搭子', count: 5, gooseId: 'yeshi', title: '夜市新星' },
  { id: 'friend-6', name: '福气满满', count: 2, gooseId: 'fuqi', title: '年货小福星' },
];

interface RankRow {
  id: string;
  name: string;
  count: number;
  self?: boolean;
  gooseId?: string;
  title?: string;
}

export function RankingOverlay({ progress, onClose }: RankingOverlayProps) {
  useEscape(onClose);
  const { pack } = useSkin();
  const [tab, setTab] = useState<'province' | 'friends'>('province');
  const noun = characterNoun(pack);
  const unit = pack === 'panpan' ? '只盼盼' : '只鹅';
  const leaderName = pack === 'panpan' ? '盼盼小队长' : '鹅村小队长';
  const friendWord = pack === 'panpan' ? '盼友' : '鹅友';

  const provinceRows = useMemo<RankRow[]>(() => {
    return PROVINCE_BASE.map(([name, base]) => ({
      id: name,
      name,
      count: base + (name === progress.province ? progress.totalCaught : 0),
      self: name === progress.province,
    })).sort((a, b) => b.count - a.count);
  }, [progress.province, progress.totalCaught]);

  const friendRows = useMemo<RankRow[]>(() => {
    const stars = totalStars(progress);
    return [
      ...FRIEND_BASE,
      {
        id: 'me',
        name: leaderName,
        count: progress.totalCaught,
        gooseId: 'snow',
        self: true,
        title: stars > 0 ? `${stars} 星队长` : '刚刚启程',
      },
    ].sort((a, b) => b.count - a.count);
  }, [progress, leaderName]);

  const rows = tab === 'province' ? provinceRows : friendRows;
  const top = rows.slice(0, 3);
  const rest = rows.slice(3);
  const maxCount = Math.max(1, rows[0]?.count ?? 1);
  const ownProvince = provinceRows.find((row) => row.self);
  const ownRank = provinceRows.findIndex((row) => row.self) + 1;

  return (
    <div
      className="overlay ranking-overlay"
      role="dialog"
      aria-modal="true"
      aria-label={`${noun}排行榜`}
    >
      <div className="ranking-board">
        <div className="clipboard-clip" aria-hidden="true">
          <span />
        </div>
        <div className="clipboard-banner ranking-banner">排行榜</div>
        <button type="button" className="clipboard-close" onClick={onClose} aria-label="关闭排行榜">
          <X size={22} strokeWidth={3.4} />
        </button>

        <div className="ranking-paper">
          <div className="ranking-tabs" role="tablist" aria-label="榜单类型">
            <button
              type="button"
              role="tab"
              aria-selected={tab === 'province'}
              className={tab === 'province' ? 'is-active' : ''}
              onClick={() => setTab('province')}
            >
              省份榜
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={tab === 'friends'}
              className={tab === 'friends' ? 'is-active' : ''}
              onClick={() => setTab('friends')}
            >
              好友榜
            </button>
          </div>

          <p className="ranking-note">
            <Info size={13} />
            {tab === 'province'
              ? `每通关一次，为家乡贡献 1 ${unit} · 你已贡献 ${progress.totalCaught} ${unit}`
              : `和${friendWord}们比比谁抓得多 · 本地趣味榜单`}
          </p>

          <div className="podium" aria-label="前三名">
            {[1, 0, 2].map((slot) => {
              const row = top[slot];
              if (!row) return null;
              return (
                <div
                  key={row.id}
                  className={`podium-card podium-${slot + 1} ${row.self ? 'is-self' : ''}`}
                >
                  {slot === 0 && (
                    <span className="podium-crown" aria-hidden="true">
                      <Crown size={22} fill="currentColor" />
                    </span>
                  )}
                  <span className="podium-medal">
                    {slot === 0 ? <Crown size={15} /> : <Medal size={15} />}
                    {slot + 1}
                  </span>
                  <span className="podium-avatar">
                    {row.gooseId ? (
                      <GoosePortrait gooseId={row.gooseId} />
                    ) : (
                      <span className="podium-province-avatar">{row.name.slice(0, 1)}</span>
                    )}
                  </span>
                  <strong>{row.name}</strong>
                  <span className="podium-count">
                    <b>{formatNumber(row.count)}</b> {unit}
                  </span>
                  <span className="podium-base" />
                </div>
              );
            })}
          </div>

          <div className="rank-list" role="list">
            {rest.map((row, index) => {
              const rank = index + 4;
              return (
                <div
                  key={row.id}
                  role="listitem"
                  className={`rank-row ${row.self ? 'is-self' : ''}`}
                >
                  <span className="rank-num">{rank}</span>
                  <span className="rank-avatar">
                    {row.gooseId ? (
                      <GoosePortrait gooseId={row.gooseId} />
                    ) : (
                      <span className="rank-province-avatar">{row.name.slice(0, 1)}</span>
                    )}
                  </span>
                  <span className="rank-main">
                    <span className="rank-name">
                      {row.name}
                      {row.self && <em>我的家乡</em>}
                    </span>
                    <span className="rank-bar" aria-hidden="true">
                      <span style={{ width: `${Math.max(10, (row.count / maxCount) * 100)}%` }} />
                    </span>
                  </span>
                  <span className="rank-count">
                    {formatNumber(row.count)} <small>{unit}</small>
                  </span>
                </div>
              );
            })}
          </div>

          {tab === 'province' && ownProvince && (
            <div className="ranking-self">
              <span className="ranking-self-icon">
                <Flame size={16} fill="currentColor" />
              </span>
              <p>
                你的家乡 <b>{ownProvince.name}</b> 当前排名 <b>第 {ownRank} 名</b>
                <small>再抓几只{noun}，帮家乡冲榜！</small>
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
