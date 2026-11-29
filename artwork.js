export const artPath=(day,thumbnail=false)=>`assets/painted/${String(day).padStart(2,'0')}${thumbnail?'-thumb':''}.webp`;
