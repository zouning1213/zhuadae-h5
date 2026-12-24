export type ItemStatus = 'board' | 'tray' | 'holding' | 'cleared';

export interface BoardItem {
  uid: string;
  type: string;
  x: number;
  y: number;
  size: number;
  rot: number;
  z: number;
  layer: number;
  status: ItemStatus;
}

export interface BoardPlacement {
  x: number;
  y: number;
  size: number;
  rot: number;
  z: number;
  layer: number;
}

export type PropName = 'remove' | 'complete' | 'shuffle';

export interface PropCounts {
  remove: number;
  complete: number;
  shuffle: number;
}

export type GameStatus = 'playing' | 'won' | 'lost';
export type LoseReason = 'tray' | 'time';

export type InvalidReason =
  | 'blocked'
  | 'no-prop'
  | 'holding-full'
  | 'tray-full'
  | 'no-plan'
  | 'no-board'
  | 'not-playing';

export interface PickEvent {
  id: number;
  kind: 'pick';
  uid: string;
  itemType: string;
  slotIndex: number;
}

export interface MatchEvent {
  id: number;
  kind: 'match';
  itemType: string;
  uids: string[];
  slotIndices: number[];
  combo: number;
  scoreGain: number;
}

export interface InvalidEvent {
  id: number;
  kind: 'invalid';
  reason: InvalidReason;
  uid?: string;
}

export interface PropEvent {
  id: number;
  kind: 'prop';
  prop: PropName;
  uids: string[];
  itemType?: string;
}

export interface ReturnEvent {
  id: number;
  kind: 'return';
  uid: string;
  itemType: string;
}

export interface TossEvent {
  id: number;
  kind: 'toss';
  featuredType: string;
  uids: string[];
}

export interface LoseEvent {
  id: number;
  kind: 'lose';
  reason: LoseReason;
}

export interface WinEvent {
  id: number;
  kind: 'win';
  stars: number;
  scoreGain: number;
  timeBonus: number;
}

export interface ReviveEvent {
  id: number;
  kind: 'revive';
  reason: LoseReason | null;
}

export type GameEvent =
  | PickEvent
  | MatchEvent
  | InvalidEvent
  | PropEvent
  | ReturnEvent
  | TossEvent
  | LoseEvent
  | WinEvent
  | ReviveEvent;

export interface GameState {
  levelId: string;
  attempt: number;
  items: BoardItem[];
  tray: string[];
  holding: string[];
  timeLeft: number;
  timeTotal: number;
  props: PropCounts;
  status: GameStatus;
  loseReason: LoseReason | null;
  paused: boolean;
  reviveUsed: boolean;
  matchedCount: number;
  score: number;
  combo: number;
  lastMatchElapsed: number;
  elapsed: number;
  eventSeq: number;
  event: GameEvent | null;
}

export type GameAction =
  | { type: 'TICK'; seconds?: number }
  | { type: 'PICK'; uid: string }
  | { type: 'USE_PROP'; prop: PropName }
  | { type: 'RETURN_HOLD'; uid: string }
  | { type: 'TOSS' }
  | { type: 'PAUSE' }
  | { type: 'RESUME' }
  | { type: 'REVIVE' };

export interface WinResult {
  levelId: string;
  stars: number;
  timeLeft: number;
  timeTotal: number;
  elapsed: number;
  score: number;
  reviveUsed: boolean;
  matchedCount: number;
  comboMax?: number;
}
