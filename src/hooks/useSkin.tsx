import { createContext, useContext } from 'react';
import { DEFAULT_SKIN_PACK, type SkinPack } from '../game/skins';

export interface SkinContextValue {
  pack: SkinPack;
  /** Character id currently chosen for the home showcase. */
  activeSkinId: string;
}

export const SkinContext = createContext<SkinContextValue>({
  pack: DEFAULT_SKIN_PACK,
  activeSkinId: 'snow',
});

export function useSkin(): SkinContextValue {
  return useContext(SkinContext);
}

export function useSkinPack(): SkinPack {
  return useContext(SkinContext).pack;
}
