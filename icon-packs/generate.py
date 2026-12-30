#!/usr/bin/env python3
from pathlib import Path
import cairosvg
ROOT=Path(__file__).resolve().parent
BASE='design/components/Icon/native/redesign/generated/images'
SHAPES={
 'HomeIcon':'M8 34 36 10 64 34 M15 29 V62 H57 V29 M29 62 V43 H43 V62',
 'ChatIcon':'M10 14 H62 V49 H34 L18 62 V49 H10 Z',
 'ChatDotsIcon':'M10 14 H62 V49 H34 L18 62 V49 H10 Z M25 32h.1 M36 32h.1 M47 32h.1',
 'FriendsIcon':'M27 14a10 10 0 1 0 0 20 10 10 0 0 0 0-20 M8 62a19 19 0 0 1 38 0 M49 20a8 8 0 1 0 0 16 M48 45a15 15 0 0 1 16 17',
 'SearchIcon':'M31 10a20 20 0 1 0 0 40 20 20 0 0 0 0-40 M46 46 63 63',
 'SettingsIcon':'M36 9v9 M36 54v9 M9 36h9 M54 36h9 M17 17l7 7 M48 48l7 7 M55 17l-7 7 M24 48l-7 7 M36 25a11 11 0 1 0 0 22 11 11 0 0 0 0-22',
 'BellIcon':'M17 49h38l-5-8V29a14 14 0 0 0-28 0v12z M29 56a7 7 0 0 0 14 0',
 'BellSlashIcon':'M17 49h38l-5-8V29a14 14 0 0 0-22-12 M29 56a7 7 0 0 0 14 0 M10 10l52 52',
 'ChannelListIcon':'M13 18h46 M13 36h46 M13 54h46 M25 13v10 M46 31v10 M32 49v10',
 'ChannelsTextIcon':'M14 18h44 M14 36h44 M14 54h44 M28 12v12 M44 30v12 M24 48v12',
 'ChannelsVoiceNormalIcon':'M29 15h14v29a7 7 0 0 1-14 0z M19 38v6a17 17 0 0 0 34 0v-6 M36 61v5 M26 66h20',
 'MicrophoneIcon':'M28 11h16v33a8 8 0 0 1-16 0z M18 37v7a18 18 0 0 0 36 0v-7 M36 62v5 M26 67h20',
 'MicrophoneSlashIcon':'M28 11h16v33a8 8 0 0 1-16 0z M18 37v7a18 18 0 0 0 36 0v-7 M36 62v5 M26 67h20 M10 10l52 52',
 'HeadphonesIcon':'M11 39v-5a25 25 0 0 1 50 0v5 M11 39h13v19H17a6 6 0 0 1-6-6z M61 39H48v19h7a6 6 0 0 0 6-6z',
 'CameraIcon':'M10 23h13l5-7h16l5 7h13v37H10z M36 31a10 10 0 1 0 0 20 10 10 0 0 0 0-20',
 'VideoCameraIcon':'M9 20h38v34H9z M47 30l16-9v32l-16-9z',
 'EnvelopeIcon':'M10 18h52v38H10z M11 22l25 20 25-20',
 'BookmarkIcon':'M19 10h34v52L36 49 19 62z',
 'CompassIcon':'M36 10a26 26 0 1 0 0 52 26 26 0 0 0 0-52 M47 25 40 42 23 49 30 32z',
 'MagnifyingGlassIcon':'M31 10a20 20 0 1 0 0 40 20 20 0 0 0 0-40 M46 46l17 17',
 'MenuIcon':'M12 19h48 M12 36h48 M12 53h48',
 'MoreHorizontalIcon':'M15 36h.1 M36 36h.1 M57 36h.1',
 'CloseLargeIcon':'M17 17l38 38 M55 17 17 55',
 'ChevronLargeDownIcon':'M17 27l19 19 19-19',
 'ChevronLargeLeftIcon':'M44 16 24 36l20 20',
 'ChevronLargeRightIcon':'M28 16l20 20-20 20',
 'ChevronLargeUpIcon':'M17 45l19-19 19 19',
 'PlusLargeIcon':'M36 12v48 M12 36h48',
 'CheckmarkLargeIcon':'M13 37l15 15 31-32',
 'TrashIcon':'M14 19h44 M27 19v-7h18v7 M20 19l3 43h26l3-43 M30 29v23 M42 29v23',
 'DownloadIcon':'M36 10v35 M22 32l14 14 14-14 M14 53v9h44v-9',
 'UploadIcon':'M36 47V12 M22 26l14-14 14 14 M14 49v12h44V49',
 'FolderIcon':'M9 20h22l6 7h26v29H9z',
 'ImageIcon':'M10 13h52v46H10z M12 51l16-16 10 9 8-7 14 14 M25 27h.1',
 'FileIcon':'M18 10h25l12 12v40H18z M43 10v13h12 M27 36h18 M27 46h18',
 'LockIcon':'M14 30h44v31H14z M23 30v-9a13 13 0 0 1 26 0v9 M36 42v8',
 'ShieldIcon':'M36 9l22 8v17c0 15-10 24-22 29-12-5-22-14-22-29V17z M26 36l7 7 14-16',
 'UserIcon':'M36 11a13 13 0 1 0 0 26 13 13 0 0 0 0-26 M10 62a26 26 0 0 1 52 0',
 'UsersIcon':'M26 13a11 11 0 1 0 0 22 11 11 0 0 0 0-22 M7 62a19 19 0 0 1 38 0 M49 20a8 8 0 1 0 0 16 M47 46a15 15 0 0 1 17 16',
 'GameControllerIcon':'M18 25h36a9 9 0 0 1 9 11l-4 17a7 7 0 0 1-12 3l-7-8H32l-7 8a7 7 0 0 1-12-3L9 36a9 9 0 0 1 9-11 M24 32v12 M18 38h12 M48 35h.1 M54 42h.1',
 'HeartIcon':'M36 59 13 37C-2 20 20 4 36 22 52 4 74 20 59 37z',
 'StarIcon':'M36 8l8 19 20 2-15 13 5 21-18-11-18 11 5-21L8 29l20-2z',
 'MusicIcon':'M28 48V15l30-5v33 M28 48c0 8-16 12-16 3s16-11 16-3 M58 43c0 8-16 12-16 3s16-11 16-3',
 'PlayIcon':'M24 14l34 22-34 22z',
 'PauseIcon':'M19 13h12v46H19z M41 13h12v46H41z',
 'RefreshIcon':'M57 25A23 23 0 0 0 17 22l-5 7 M12 17v12h12 M15 47a23 23 0 0 0 40 3l5-7 M60 55V43H48',
 'PaintPaletteIcon':'M36 10a26 26 0 1 0 0 52h4a6 6 0 0 0 4-10c-3-4-1-8 5-8h4a9 9 0 0 0 9-9A25 25 0 0 0 36 10z M22 31h.1 M31 20h.1 M46 22h.1',
 'WifiIcon':'M8 26a42 42 0 0 1 56 0 M17 36a29 29 0 0 1 38 0 M26 46a15 15 0 0 1 20 0 M36 58h.1',
}
def main():
 for pack in ('crimson','violet-eclipse'):
  accent, shadow = ('#FF315B','#5A1028') if pack == 'crimson' else ('#B58CFF','#38205F')
  out=ROOT/'packs'/pack/BASE
  out.mkdir(parents=True,exist_ok=True)
  paths=[]
  for name,path in SHAPES.items():
   svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="72" height="72" viewBox="0 0 72 72">\n  <defs><linearGradient id="ink" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="{shadow}"/></linearGradient></defs>\n  <g fill="none" stroke-linecap="round" stroke-linejoin="round">\n    <path d="{path}" stroke="{shadow}" stroke-width="9" opacity=".72"/>\n    <path d="{path}" stroke="url(#ink)" stroke-width="6.5"/>\n    <path d="{path}" stroke="#FFF4FA" stroke-width="2.1" opacity=".96"/>\n    <path d="M8 18V9h9 M55 9h9v9 M64 54v9h-9 M17 63H8v-9" stroke="{accent}" stroke-width="2.2" opacity=".9"/>\n  </g>\n  <circle cx="58" cy="14" r="2.2" fill="#FFF"/><circle cx="14" cy="58" r="1.5" fill="{accent}"/>\n</svg>'''
   dest=out/(name+'.png')
   cairosvg.svg2png(bytestring=svg.encode(),write_to=str(dest),output_width=72,output_height=72)
   paths.append(f'{BASE}/{name}.png')
  tree=ROOT/'trees'/(pack+'.txt')
  tree.parent.mkdir(parents=True,exist_ok=True)
  tree.write_text('\n'.join(paths)+'\n',encoding='utf-8')
  print(f'{pack}: {len(paths)} Discord UI icons')
if __name__=='__main__': main()