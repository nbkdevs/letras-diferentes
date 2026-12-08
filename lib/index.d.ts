export interface StyleInfo { id: string; name: string; category: string }
export interface StyledText extends StyleInfo { text: string }
export interface FrameInfo { id: string; name: string; left: string; right: string }
export interface CharCount { codePoints: number; utf16: number }
export declare const version: string;
export declare function stylize(text: string, styleId?: string): string;
export declare function allStyles(text: string, category?: string): StyledText[];
export declare function normalize(text: string, opts?: { stripSymbols?: boolean }): string;
export declare function countChars(text: string): CharCount;
export declare function frame(text: string, frameId: string): string;
export declare function listStyles(): StyleInfo[];
export declare function listFrames(): FrameInfo[];
export declare const estilizar: typeof stylize;
export declare const todosEstilos: typeof allStyles;
export declare const normalizar: typeof normalize;
export declare const contarCaracteres: typeof countChars;
export declare const moldura: typeof frame;
export declare const listarEstilos: typeof listStyles;
export declare const listarMolduras: typeof listFrames;
