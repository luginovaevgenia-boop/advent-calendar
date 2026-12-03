export const artPath=(day,thumbnail=false)=>`assets/painted-v2/${String(day).padStart(2,'0')}${[3,19].includes(day)?'-sweater':''}${thumbnail?'-thumb':''}.webp`;
