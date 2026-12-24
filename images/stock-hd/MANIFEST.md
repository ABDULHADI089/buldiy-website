# Stock photos HD (v4.2): manifest

Folder: `images/stock-hd/`. Each photo is three WebP files: `{slug}-800.webp`, `{slug}-1600.webp` and `{slug}-2400.webp`. The widths are 800, 1600 and 2400 px; the heights follow the aspect ratio shown. The five v4.4 `*-pro` photos also have two 16:10 wide files, `{slug}-wide-800.webp` (800 px) and `{slug}-wide-1600.webp` (1600 px); there is no wide 2400 file. The four v4.5 photos (`careers-hero`, `careers-culture`, `ai-hero`, `ai-detail`) have all three wide sizes (800, 1600, 2400).

Export settings: WebP, method 6, sRGB. Quality 82 except these 2400 px files: `crm-panel-2400.webp` q72, `webdesign-scene-2400.webp` q72, `social-qa-2400.webp` q72, `marketing-panel-2400.webp` q66, `photovideo-panel-2400.webp` q54 (originals with no embedded profile are treated as sRGB). Each original is cropped to the aspect ratio of its slot, then resized with Lanczos. Source: Pexels originals, all at least 2400 px wide. Licence for every photo: Pexels License (free to use, https://www.pexels.com/license/).

Old files are not deleted. The HTML still points at `images/photos/` and is not changed in this step.

## Slots and files

| Slug | Replaces (page, slot, old file) | Subject | Aspect | 800 KB | 1600 KB | 2400 KB | Source URL | Photographer | Licence |
|---|---|---|---|---|---|---|---|---|---|
| `crm-panel` | index.html: Home flight panel CRM (href crm.html). Old: images/photos/abstract-tech-1 | Woman with a headset at monitors in a dark, blue-lit control room | 4:5 | 70.6 | 229.7 | 337.3 | https://www.pexels.com/photo/woman-in-control-room-monitoring-screens-39071423/ | Caleb Oquendo | Pexels License |
| `webdesign-panel` | index.html: Home flight panel Web Design (href web-design.html). Old: images/photos/design-work-1 | Laptop showing a website on a desk in a dark room | 4:5 | 11.8 | 30.5 | 56.6 | https://www.pexels.com/photo/black-flat-screen-computer-monitor-4069064/ | Stefan Lobont | Pexels License |
| `social-panel` | index.html: Home flight panel Social Media (href social-media.html). Old: images/photos/phone-social-3 | Person filming with a phone on a gimbal, red light | 4:5 | 18.8 | 47.7 | 91.6 | https://www.pexels.com/photo/a-person-using-a-smartphone-on-a-gimbal-13807652/ | Tahir Osman | Pexels License |
| `webdesign-scene` | index.html: Home scene Web Design (scene--web). Old: images/photos/design-work-3 | Man at a desk in a red-lit room, laptop showing a website, monitor showing a video call | 16:9 | 48.3 | 196.7 | 309.9 | https://www.pexels.com/photo/man-sitting-on-black-office-chair-while-using-laptop-12812687/ | Rubaitul Azad | Pexels License |
| `social-scene` | index.html: Home scene Social Media (scene--social). Old: images/photos/phone-social-4 | Smiling woman lit by her phone in a dark room | 16:9 | 11.6 | 31.9 | 55.9 | https://www.pexels.com/photo/woman-smiling-while-using-cellphone-in-the-dark-5473880/ | cottonbro studio | Pexels License |
| `og-home` | index.html: OG and Twitter image only, not shown on the page. Old: images/photos/agency-1-1600 | Creative team around a table with tablets, laptops and colour swatches, seen from above | 3:2 | 50.1 | 137.4 | 243.5 | https://www.pexels.com/photo/creative-team-collaborating-in-modern-office-39190570/ | Vitaly Gariev | Pexels License |
| `marketing-card-webdesign` | marketing.html: services card Web Design (stack card, href web-design.html). Old: images/photos/design-work-4 | Laptop glowing in a dark room, coloured screen | 3:2 | 24.4 | 72.1 | 164.7 | https://www.pexels.com/photo/semi-opened-laptop-computer-turned-on-on-table-2047905/ | Junior Teixeira | Pexels License |
| `marketing-card-social` | marketing.html: services card Social Media (stack card, href social-media.html). Old: images/photos/phone-social-1 | Overhead shot of a hand holding a phone in a red-lit dark room | 3:2 | 16.2 | 41.8 | 75.9 | https://www.pexels.com/photo/overhead-shot-of-a-person-using-a-cellphone-7278805/ | MART PRODUCTION | Pexels License |
| `social-hero` | social-media.html: inner hero visual (hero__visual-social). Old: images/photos/phone-social-4. Also the OG and Twitter image on social-media.html (old: phone-social-4-1600) | Hands holding a phone showing a photo feed, warm dark room | 3:2 | 12.0 | 28.3 | 51.9 | https://www.pexels.com/photo/person-holding-black-mobile-phone-6279114/ | Artem Podrez | Pexels License |
| `social-qa` | social-media.html: Q&A card (grid-split figure). Old: images/photos/phone-social-3 | Phone on a tripod recording a desk set-up in a studio | 3:2 | 19.6 | 163.1 | 284.1 | https://www.pexels.com/photo/recording-video-of-desk-with-cellphone-13069979/ | Anderson Martins | Pexels License |
| `webdesign-hero` | web-design.html: hero frame (frame__img). Old: images/photos/design-work-1. Also the OG and Twitter image on web-design.html (old: design-work-1-1600) | Laptop with a grid of images on a desk in a dark room, city lights through the window | 3:2 | 8.3 | 23.9 | 54.7 | https://www.pexels.com/photo/laptop-computer-beside-a-cup-8037008/ | SHVETS production | Pexels License |
| `contact-postcard` | contact.html: postcard (postcard img). Old: images/photos/cyprus-1. Also the OG and Twitter image on contact.html (old: cyprus-1-1600) | Two colleagues at monitors in a dark studio | 3:2 | 27.4 | 105.7 | 303.9 | https://www.pexels.com/photo/people-looking-at-the-screen-8102700/ | Ron Lach | Pexels License |
| `og-crm` | crm.html: OG and Twitter image only, not shown on the page. Old: images/photos/crm-1600 | Monitor showing a sales dashboard in an office, two people in the background | 3:2 | 23.5 | 59.6 | 103.1 | https://www.pexels.com/photo/computer-monitor-with-stock-exchange-figures-in-an-office-8204311/ | Kampus Production | Pexels License |
| `marketing-panel` | New: Home horizontal services track (5 panels). No old file replaced | Team reviewing an ad spend breakdown on a monitor and a tablet, seen from above | 4:5 | 83.3 | 304.5 | 385.1 | https://www.pexels.com/photo/a-group-of-people-discussing-charts-6476260/ | Mikael Blomkvist | Pexels License |
| `photovideo-panel` | New: Home horizontal services track (5 panels). No old file replaced | Man holding a camera rig with a bright spotlight, dark set | 4:5 | 18.7 | 276.6 | 383.5 | https://www.pexels.com/photo/man-in-sweater-holding-a-black-video-camera-7239913/ | Harry Shelton | Pexels License |
| `crm-panel-2` | New alternative to crm-panel for the Home horizontal services track (crm-panel is kept) | Team at a large dashboard screen, one person pointing at charts (right half of the original frame) | 4:5 | 33.3 | 117.7 | 260.6 | https://www.pexels.com/photo/brainstorming-during-presentation-15096572/ | Muhammad Jawadur Rahman | Pexels License |
| `webdesign-panel-2` | New alternative to webdesign-panel for the Home horizontal services track (webdesign-panel is kept) | Bright laptop on a desk with a design image grid on screen | 4:5 | 33.8 | 126.6 | 304.7 | https://www.pexels.com/photo/person-using-macbook-3585000/ | cottonbro studio | Pexels License |
| `marketing-pro` | New (v4.4): Home services track and marketing.html (services card). No old file replaced | Overhead view of a team around a table with campaign papers ("Marketing strategy", "Trends"), charts and laptops | 4:5; wide 16:10 (`-wide-800` 49.9 KB, `-wide-1600` 142.7 KB) | 79.8 | 249.0 | 417.8 | https://www.pexels.com/photo/7688329/ | Kindel Media | Pexels License |
| `crm-pro` | New (v4.4): Home services track and crm.html. No old file replaced | Two colleagues in dark suits at dual monitors with dashboards in a bright office; a third man stands behind them | 4:5; wide 16:10 (`-wide-800` 23.0 KB, `-wide-1600` 52.7 KB) | 26.8 | 71.4 | 126.2 | https://www.pexels.com/photo/8353831/ | Kampus Production | Pexels License |
| `webdesign-pro` | New (v4.4): Home services track and web-design.html. No old file replaced | Man in a grey knit sweater seen from behind at a desk with two monitors; one shows a dark website design ("About Us") | 4:5; wide 16:10 (`-wide-800` 27.6 KB, `-wide-1600` 66.2 KB) | 46.5 | 112.9 | 194.0 | https://www.pexels.com/photo/16129700/ | Lisa Fotios | Pexels License |
| `social-pro` | New (v4.4): Home services track and social-media.html. No old file replaced | Young man in a black T-shirt with a notebook, recording on a phone on a ring light in a living room | 4:5; wide 16:10 (`-wide-800` 24.2 KB, `-wide-1600` 64.7 KB) | 43.9 | 150.4 | 327.8 | https://www.pexels.com/photo/6593719/ | Anna Shvets | Pexels License |
| `photovideo-pro` | New (v4.4): Home services track and photo-video.html. No old file replaced | Man in a striped shirt filming with a camera on a tripod in a park, natural daylight | 4:5; wide 16:10 (`-wide-800` 36.5 KB, `-wide-1600` 93.6 KB) | 72.7 | 185.3 | 366.6 | https://www.pexels.com/photo/14933978/ | Zain Ali | Pexels License |
| `careers-hero` | New (v4.5): careers.html hero. No old file replaced | Diverse team of colleagues leaning over a table of documents and folders in a bright modern office | 4:5; wide 16:10 (`-wide-800` 51.4 KB, `-wide-1600` 128.2 KB, `-wide-2400` 227.0 KB) | 62.4 | 165.7 | 396.3 | https://www.pexels.com/photo/8117465/ | Ivan S | Pexels License |
| `careers-culture` | New (v4.5): careers.html culture section. No old file replaced | Woman in a white headscarf working on a laptop at an outdoor café table, greenery and glass behind her | 4:5; wide 16:10 (`-wide-800` 49.2 KB, `-wide-1600` 120.4 KB, `-wide-2400` 213.4 KB) | 79.4 | 192.3 | 358.7 | https://www.pexels.com/photo/8640075/ | Pavel Danilyuk | Pexels License |
| `ai-hero` | New (v4.5): buldiy-ai.html hero. No old file replaced | Woman coding on a large desktop screen in an office, seen from behind, code on screen | 4:5; wide 16:10 (`-wide-800` 44.2 KB, `-wide-1600` 113.6 KB, `-wide-2400` 251.7 KB) | 61.6 | 158.7 | 361.7 | https://www.pexels.com/photo/12899196/ | Mizuno K | Pexels License |
| `ai-detail` | New (v4.5): buldiy-ai.html detail. No old file replaced | Top-down close-up of hands typing on a laptop keyboard in a dark room, the bright screen glowing below | 4:5; wide 16:10 (`-wide-800` 15.3 KB, `-wide-1600` 37.6 KB, `-wide-2400` 66.3 KB) | 29.9 | 78.2 | 140.2 | https://www.pexels.com/photo/11495746/ | Towfiqu barbhuiya | Pexels License |

Total weight of the 100 WebP files in this folder (51 from v4.2, 25 from v4.4, 24 from v4.5): 12428.2 KB (12.14 MB). The 51 v4.2 files are 5972.5 KB; the 25 v4.4 files are 3052.2 KB; the 24 v4.5 files are 3403.6 KB.

## Originals

| Pexels ID | Original size (px) | Used for slug |
|---|---|---|
| 39071423 | 5464x8192 | `crm-panel` |
| 4069064 | 3265x4898 | `webdesign-panel` |
| 13807652 | 4160x6240 | `social-panel` |
| 12812687 | 3024x4032 | `webdesign-scene` |
| 5473880 | 6503x4336 | `social-scene` |
| 39190570 | 3840x2160 | `og-home` |
| 2047905 | 3648x5472 | `marketing-card-webdesign` |
| 7278805 | 6000x4000 | `marketing-card-social` |
| 6279114 | 6135x3451 | `social-hero` |
| 13069979 | 3456x5184 | `social-qa` |
| 8037008 | 6085x4057 | `webdesign-hero` |
| 8102700 | 4160x6240 | `contact-postcard` |
| 8204311 | 5818x3884 | `og-crm` |
| 6476260 | 5260x3510 | `marketing-panel` |
| 7239913 | 6048x4024 | `photovideo-panel` |
| 15096572 | 5640x3659 | `crm-panel-2` |
| 3585000 | 2647x3963 | `webdesign-panel-2` |
| 7688329 | 5184x3888 | `marketing-pro` |
| 8353831 | 6016x4016 | `crm-pro` |
| 16129700 | 3888x5184 | `webdesign-pro` |
| 6593719 | 5707x3805 | `social-pro` |
| 14933978 | 4000x6000 | `photovideo-pro` |
| 8117465 | 4700x3135 | `careers-hero` |
| 8640075 | 3840x5760 | `careers-culture` |
| 12899196 | 4000x6000 | `ai-hero` |
| 11495746 | 5875x3917 | `ai-detail` |

## Notes

- Photographer names were read from each Pexels photo page. Pexels shows only a profile name for some photographers (for example MART PRODUCTION and cottonbro studio); those are given as shown.
- No stock photo here shows a readable logo or brand name. One phone screen in the social hero shows a small username; the screen content is not legible at normal size.
- Quality: the 2400 px files above q82 were lowered to keep them small. `crm-panel-2400.webp` (q72, 337 KB), `webdesign-scene-2400.webp` (q72, 310 KB) and `social-qa-2400.webp` (q72, 284 KB) are at or under target. `marketing-panel-2400.webp` is at q66 (385 KB) and `photovideo-panel-2400.webp` at q54 (384 KB): q72 gave 437 KB and 694 KB, so the lower quality is what brought them under the 400 KB target. The photovideo file is grainy, so its lower quality is most visible in the dark areas; a visual check of the 2400 file is worth doing.
- Rejected for the new slots: bright laptop shots whose screens show third-party logos or brand names (an Android developer page, a Canva editor, an Apple Store checkout, a coaching site, a Samsung display bezel); landscape shots under 3000 px high, which would need upscaling for a 4:5 2400 px export.
- Mood only. These are decorative images: alt text empty and no captions naming Buldiy's team or work.
- Not filled: none for the v4.2 slots. All 11 inline stock slots and the 5 OG or Twitter tags that pointed at stock files now have a replacement. `og-home` and `og-crm` replace OG tags that had no visible slot. The four new panels (`marketing-panel`, `photovideo-panel`, `crm-panel-2`, `webdesign-panel-2`) are for the Home horizontal services track and have no old file.
- v4.4 (`marketing-pro`, `crm-pro`, `webdesign-pro`, `social-pro`, `photovideo-pro`): people at work in natural light, mood only; alt text empty, no captions. Each original is at least 2400 px wide and at least 3000 px high (needed for a 4:5 2400 px file). Export: WebP method 6, sRGB, metadata removed, Lanczos resize. Quality 80 for every file except `marketing-pro-2400.webp` (q76, 417.8 KB), which was lowered to stay under 450 KB (not below q70).
- v4.4 checks: each 4:5 crop was viewed at 1600 px and a 100% crop of the most compressed 2400 file was checked for sharpness. Faces are visible and not cut through in all five 4:5 crops (`crm-pro` was framed to keep the standing man's face in). No readable brand name in the 4:5 crops of `marketing-pro`, `crm-pro` or `social-pro`. Marks left in place as compromises: `photovideo-pro` has a small Sony wordmark on the camera body (readable only at 2x zoom, not at normal size at 1600 px); the man in `webdesign-pro` runs to the right edge of the source frame, and the 16:10 crop of `marketing-pro` shows a generic "Insurance" sheet at the top right (the 4:5 crop does not). Swap any of these if the client objects.
- Rejected for the v4.4 slots: 7988086 (ASUS mark on the laptop bezel, in every 4:5 crop); 2102416 (Apple and Dell laptop and monitor); 17094508 (Godox softboxes); 3062541 and 36287813 (RED and RONIN camera names); 18366238 and 10763585 (Nikcam and SmallHD monitor names); 13146229 (Manfrotto tripod logo); 8088396 (too dark); 36697538, 39190671 and 36697247 (3840x2160 originals, under 3000 px high). For `photovideo-pro`, earlier picks 8390627 (DJI and monitor brand marks, Mickey Mouse shirt print: replaced at the coordinator's request) and 19501424 (RONIN gimbal name), 15482284 (silhouette, too dark), 33499834 (dark concert set), and 12458999, 9834137 and 4712353 (under 3000 px high).
- No page uses the v4.4 photos yet. The HTML is not changed in this step.
- v4.5 (`careers-hero`, `careers-culture`, `ai-hero`, `ai-detail`, for the careers and AI pages, not yet built): each photo has a 4:5 set (`{slug}-800/-1600/-2400.webp`, 800 x 1000, 1600 x 2000, 2400 x 3000) and a 16:10 set (`{slug}-wide-800/-1600/-2400.webp`, 800 x 500, 1600 x 1000, 2400 x 1500). All 24 files: WebP method 6, quality 80 (never below 70), sRGB, metadata removed, Lanczos resize. Every 2400 file is under 450 KB (largest: `careers-hero-2400.webp`, 396 KiB). Originals are at least 2400 px wide. `careers-hero` (4700 x 3135) gives a 2508 px wide 4:5 crop, the others have more room. Mood only: alt text empty, no captions. Checked by eye at 1600 px. No readable brand marks: the laptop lid in `careers-culture` and the disc under the screen in `ai-hero` are blank. The code on the `ai-hero` screen is generic HTML. `careers-culture` is in soft daylight, not bright sun. Rejected in this batch: 17754403 (café window light; its 2400 4:5 file was 614 KiB even at q70, from foliage detail), 7550824 (483 KB at q80), 3584969 and 3584970 (Photoshop and Lightroom icons on screen), 36747234 (Lenovo and AMD marks), 326514 (Photoshop CC UI), 5908814 (readable third-party site UI), 16129728 (HP logo), 36706460 (readable document UI), 4468092 (MacBook Air text on the body), 6588437 (Dell logo).
