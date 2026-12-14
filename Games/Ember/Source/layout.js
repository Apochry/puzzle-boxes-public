// Shared measurements, mirrored from the Blender scripts.
export const MX=c=>-2.95+.6*c, MY=r=>1.25-.58*r
export const RX=j=>-2.85+.19*j, RY=l=>-1.0-.22*l
export const SX=j=>.75+.2*j, SY=l=>1.15-.22*l
export const DX=i=>-2.04+.68*i
export const AX=-2.5,AY=-.7,AZ=1.0,PITCH=.46,CUBE=.4,FIELDZ=5.3,RISE=3.2
export const cellxy=i=>{const r=Math.floor(i/4),c=i%4;return [AX-.28-PITCH*c,AY-.28-PITCH*r]}
export const tray=k=>[-4.77+.46*(k%6),k<6?-3.86:-4.33,.1]
export const cellp=i=>[MX(i%5),MY(Math.floor(i/5))]
