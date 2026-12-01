export const artPath=(day,thumbnail=false)=>`assets/painted-v2/${String(day).padStart(2,'0')}${thumbnail?'-thumb':''}.webp`;
