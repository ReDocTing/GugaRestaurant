# Guga Restaurant V2.2

[中文](README.md) | **English**

A fully automatic helper for the "食有老饕" (Gourmet Guests) restaurant activity at 缘缘庄 in Arknights: Endfield. Stand next to the counter, click **Start**, and it takes over: receiving gourmet guests, reading their orders, cooking, serving dishes and drinks, triggering the full-house bonus (满堂彩), settling the round, and walking back to the counter for the next one. No keyboard or mouse input needed, and it can loop indefinitely.

![Cover](cover.jpg)

- Author: ReDocTing
- License: MIT (see [LICENSE](LICENSE))
- New in V2.2: a **main dish** choice: **红蕊奶酪蛋糕 (cheesecake, new, default)** or **界龙肉卷 (meat roll, the V2.1 setup)**. Set the in-game menu to the matching set
- V2.2 measured (cheesecake setup, 试营业 / trial business mode, author's dev setup): 5 rounds in a row averaged 5763 revenue, every guest who came was fully served, the full-house bonus started with 124 s left on average, never got lost
- V2.1 measured (meat-roll setup, 正式经营 / regular business mode, author's dev setup): 12 rounds in a row averaged 5690 revenue (lowest 5437), all 12 served all 15 tables, never got lost
- Demo video: [Bilibili BV1HoWT6DEAS](https://www.bilibili.com/video/BV1HoWT6DEAS/)

> The game UI is in Chinese, and so are the program's interface, logs and most code comments.

## Download & use (no Python needed)

Download `GugaRestaurant_V2.2.zip` (user build, about 200MB) from **[Releases](../../releases/latest)**, unzip it anywhere, and double-click `咕嘎餐馆.exe`. (The V2.1 package is still in [Releases](../../releases).)

1. Windows 10 / 11. Run the game in **windowed mode at 1920×1080**. Keep the game window uncovered and don't touch the mouse or keyboard while it runs (it works by reading the screen).
2. Pick the 「食有老饕」 theme, and set up the menu and kitchen as described in [In-game setup](#in-game-setup-menu-and-kitchen) below.
3. Stand next to the 「开始经营」 (Start business) prompt at the 缘缘庄 counter, facing the counter.
4. Start the program (it needs administrator rights because the game runs as administrator; click "Yes"), pick the number of rounds, the mode and the main dish (it must match the in-game menu), then click 「开始挂机」 (Start). Regular business mode (正式经营) uses up about 60 customer supply per round.
5. **Emergency stop**: press the `~` key (above Tab), or click 「停止」 (Stop).
6. Each round's result is appended to `对局记录.csv` next to the program, which opens directly in Excel.

> Keep the unzipped folder together: `picture_laotao`, `menu` and `test_channel` hold the images and data used for recognition. Don't delete or rename them.
>
> The exe isn't code-signed. If Windows shows "Windows protected your PC", click "More info" → "Run anyway". Some antivirus software may flag it (a Python-packaged program that simulates key presses); add an exception if so.

## In-game setup (menu and kitchen)

The program was built around the author's setup. With a different one it may misrecognize things or click the wrong item. V2.2 has two setups: **whichever main dish (主菜) you pick in the program, use that menu in the game**. The program also shows the menu, drink and kitchen screenshots below: they pop up the first time you open it, and afterwards click the **查看游戏内设置** (View in-game setup) button under 「开始前准备」 (or **游戏内设置** under 「运行设置」).

| 「主菜」 in the program | In-game menu | Notes |
|---|---|---|
| 奶酪蛋糕 (default) | [V2.2 cheesecake setup](#v22-cheesecake-setup-default) | New in V2.2; the full-house bonus starts earlier |
| 界龙肉卷 | [V2.1 meat-roll setup](#v21-meat-roll-setup-kept) | The original V2.1 setup; behaves exactly like V2.1 |

### V2.2 cheesecake setup (default)

<img src="docs/menu_v22.jpg" width="640" alt="V2.2 menu">

**Dishes (in this order)**: 红蕊奶酪蛋糕, 雪绵豆沙, 酸莓布丁, 鲜奶炖蛋, 糯米凉糕, 手擀素面, 茄汁白瓜, 莓果甜汤

> ⚠️ **Don't swap any of these 8 dishes.** The game requires at least one staple (主食), one main course (菜肴), one dessert (甜品) and one soup (汤羹). This set has exactly one staple, one main course and one soup, so gourmet guests No. 1, 2 and 4 (who order two staples / main courses / soups, which a drink can't make up for) never come; and no dessert is salty, so both desserts guest No. 3 orders can be the cheesecake. The other guests order one dish plus one drink, and a correct drink keeps the streak going.

- **红蕊奶酪蛋糕** is the main dish: it's the only one the program cooks (it finds this dish's card in the cooking screen).
- **糯米凉糕**: as in V2.1, one portion is cooked at the start and left in the first counter slot as the positioning origin (turning it off made the opening moves worse).

**Drinks**: same as V2.1 (see the meat-roll setup below: 霞莓饮 first, 潮前龙井 second).

**Kitchen (author's V2.2 setup)**

<img src="docs/kitchen_v22.jpg" width="640" alt="V2.2 kitchen setup">

| Kitchen | Operators | Operator bonuses |
|---|---|---|
| 厨房一 (Kitchen 1) | 大厨卡缪, 大厨赛希 | dessert (甜品), premium (珍馐) |
| 厨房二 (Kitchen 2) | 大厨萤石, 大厨安塔尔 | premium (珍馐), soup (汤羹) |
| 厨房三 (Kitchen 3) | 大厨佩丽卡, 大厨埃特拉 | main course (菜肴), premium (珍馐) |

- Other operators work too, with different revenue; but every kitchen needs **at least one operator** or the round can't start.

### V2.1 meat-roll setup (kept)

Use this when 「主菜」 is set to 「界龙肉卷」 in the program. It's exactly the V2.1 setup.

#### Menu: 8 dishes + 6 drinks

<img src="docs/menu.jpg" width="640" alt="Menu">

**Dishes (in this order)**: 界龙肉卷, 茄汁白瓜, 糯米凉糕, 酸辣汤, 手擀素面, 肉包子, 菌菇蒸饺, 豌杂拌面

> ⚠️ **Don't change any of these 8 dishes or their order.** The whole menu was picked by checking it against each gourmet guest's order requirements, and the program's order matching is written for exactly this menu. Swapping any dish can make guests' orders impossible to satisfy and break the serving streak.

- **界龙肉卷** is the main dish: it's the only one the program cooks (it finds this dish's card in the cooking screen).
- **糯米凉糕**: one portion is cooked at the start and left in the first slot of the counter as the positioning origin; it's never picked up.

**Drinks (in this order)**: 瓶装霞莓饮 (fruit-scented / 果香), 潮前龙井 (tea-scented / 茶香), 梨花香茶, 大碗碎茶, 瓶装脆蔗汁, 玉米汁

<img src="docs/drinks.jpg" width="640" alt="Drinks">

- **霞莓饮 must be first and 潮前龙井 second**: the program clicks fixed positions in the drink station panel (top-left = fruit-scented, top-right = tea-scented).

#### Kitchen

<img src="docs/kitchen.jpg" width="640" alt="Kitchen setup">

| Kitchen | Operators |
|---|---|
| 厨房一 (Kitchen 1) | 大厨狼卫, 大厨别礼 |
| 厨房二 (Kitchen 2) | 大厨莱万汀, 大厨秋栗 |
| 厨房三 (Kitchen 3) | 大厨余烬, 大厨卡缪 |

- Assist role (协助职责): an operator with 结账 (checkout) / 上饮品 (serve drinks) / 上菜 (serve dishes); quality control (品质把控) gives +8% chance of premium dishes (珍馐) in all kitchens.
- Kitchen operators affect cooking speed and the premium-dish chance. Other operators work too, with different revenue; but every kitchen needs **at least one operator** or the round can't start.

## Recommended: use MaaEnd to get back to the counter

**Recommended.** The program can't get back to the counter by itself: without MaaEnd it still runs, but after each round you have to walk the character back to the 「开始经营」 prompt at the counter yourself before the next round. With [MaaEnd](https://github.com/MaaEnd/MaaEnd) installed and switched on in the program, it handles these two jobs, so rounds can run back to back:

- Before opening, read the minimap to measure the camera heading and turn to face the counter exactly
- Between rounds, locate itself on the minimap and pathfind back to the counter

**How to turn it on:**

1. Download and install MaaEnd yourself (it's not included in this project; tested with v2.35.0).
2. In Guga Restaurant's 「运行设置」 (Run settings), click **选择文件夹** (Choose folder) and pick the folder that contains `MaaEnd.exe`.
3. Switch **MaaEnd** to 「开」 (On). A green 「✓ 已开启」 line means it's ready.

If MaaEnd isn't set up properly, the folder is wrong, or it fails to reach the counter, walk the character back to the 「开始经营」 prompt yourself. If a major MaaEnd update breaks it, switch it off and walk back manually after each round.

## What's new in V2.2

- New **main dish** choice (in 「运行设置」 / Run settings): **奶酪蛋糕** (cheesecake, new, default) / **界龙肉卷** (meat roll, the V2.1 setup). The choice decides which dish card, pickup prompt and hotbar icon the program looks for, and how it checks guests' orders
- New V2.2 cheesecake menu: one staple, one main course, one soup and five desserts. Guests No. 1, 2 and 4 (two-dish orders) don't come, and both desserts guest No. 3 orders are served as cheesecake
- Measured (cheesecake setup, trial business mode, 5 rounds in a row): revenue 5873 / 5768 / 5577 / 5996 / 5602, average 5763; every guest who came was fully served (15 tables in 3 rounds; only 14 guests came in the other 2); the full-house bonus started with 115–145 s left; never got lost, no guest left behind
- The MaaEnd hint under 「运行设置」 now recommends installing it: without it you walk back to the counter yourself after each round
- The in-game setup is shown inside the program (it pops up the first time; there's a prominent 「查看游戏内设置」 button under 「开始前准备」) and shows the menu, drinks and kitchen for the chosen main dish (screenshots + text), so anyone who gets the exe can set the game up
- Recipe data completed to all 44 dishes (`menu/dishes.json`, with ingredients and tags)
- The meat-roll setup behaves the same as in V2.1

## What's new in V2.1

- Faster dish pickup: about 3.1 → 2.0 s for one dish, 4.8 → 2.3 s for two
- Faster serving: the gap between two items for the same table dropped from about 1.1 s to 0.5 s
- Stopping now immediately releases every key and mouse button
- When heading out straight from the serving counter, it first returns to the drink station if it's too far away, which reduces wrong turns
- Fixed the "tables fully served" count
- No more Windows throttling: when the program's window sits behind the game, Windows 11 can put it into Efficiency Mode and recognition gets several times slower. It now opts out of power throttling and raises its own priority at startup (only for this program; no system settings are changed)
- After the full-house bonus, it keeps one tea and one fruit drink in hand when restocking; tables whose request was read get what they asked for first
- After the full-house bonus ends, if no table is waiting for food and a new guest is on the way, it goes straight to the guest when holding at least one dish and one drink, instead of restocking first
- In regular business mode, it stops with a message when customer supply runs out (about 60 per round) instead of retrying over and over
- Fixed: with Windows display scaling at 125% / 150%, the 「开始挂机」 (Start) button got squeezed out of the window
- Optional MaaEnd support for getting back to the counter: pick the MaaEnd folder in the UI and switch it on (works fine without it)
- Slimmer: always uses the 「王」-route navigation; the old navigation and hall-positioning code is removed (800+ fewer lines, user build about 37MB smaller)
- Fixed: on PCs with fewer cores, the program could max out the CPU (for example at the drink station) and make the game freeze or crash. It now runs at the same (normal) priority as the game, and on PCs with fewer than 16 threads, text recognition and image matching use at most half the cores

## Run from source

Requires Windows 10 / 11 and Python 3.9 (tested with 3.9.13).

```bat
python -m venv venv
venv\Scripts\pip install -r requirements.txt
```

Open a command prompt **as administrator** in this folder:

```bat
venv\Scripts\python guga_app.py
```

## Build the exe

```bat
venv\Scripts\python build.py
```

This creates `dist\咕嘎餐馆_V2.2\` (the exe plus the images and data it needs). Zip the whole folder to share it.

## Files

| File / folder | Purpose |
|---|---|
| `guga_app.py` | User interface (tkinter): start/stop, live table status, recent rounds, statistics |
| `laotao_bot.py` | Core logic: screen recognition, navigation, receiving guests, reading orders, cooking, serving, full-house bonus, settlement. Running it directly opens a developer UI with debug controls |
| `hall_locator.py` | Screen mask used in recognition: hides the UI areas that change, so only the restaurant's fixed scenery is compared |
| `maaend_bridge.py` | Calls the user's own MaaEnd install (minimap positioning, pathfinding back to the counter); in the packaged build the exe runs it itself |
| `record_file.py` | Reads and writes `对局记录.csv`; still works after the file has been edited and re-saved in Excel / WPS with a different encoding or format |
| `laotao_config.json` | All parameters (walk durations, wait times, number of drinks, etc.) |
| `picture_laotao/` | Template images for recognition (F prompts, UI buttons, dish icons, etc.) and the UI avatar |
| `menu/` | Menu and gourmet-guest order rules |
| `test_channel/nodes`, `places_clean` | Reference images for navigation and the facing check |
| `test_channel/wang_params.json` | Parameters learned automatically while walking |
| `build.py` | Builds the user version |

## How it works

- **Recognition**: OpenCV template matching finds F prompts, UI elements and dish icons; RapidOCR reads the order text in the guests' speech bubbles.
- **Positioning**: the drink station is the single origin (confirmed by its F prompt plus OCR reading 「饮」). To get back to it, the character walks into the counter until blocked, then slides along the counter until the prompt appears.
- **Navigation**: drink station → middle aisle → along the aisle to the right row → sideways to the table (a fixed 「王」-shaped route). At each node the camera is straightened using the **vanishing point** of the floor lines (it moves when the camera turns, but not when the character is merely off to one side). At the table, the character uses the position of the **table number sign** on screen to reach a standard standing spot, and checks the other visible signs to confirm it isn't at the wrong table or past it. Each trip's actual walk times are blended slightly into the learned parameters.
- **Orientation fallback**: pressing F sometimes swings the camera off or even turns it around. Before setting out, it compares the view with "facing the counter" samples and, if they don't match, tries all four directions to recover. If it can't get back to the drink station, the round is treated as lost: it ends that round and starts the next.
- **Business logic**: dishes and drinks (tea-scented / fruit-scented) are matched to each gourmet guest's identity and order, and a drink whose request couldn't be read is held back rather than guessed. It cooks more when the counter runs low; after fully serving 8 tables it refills the kitchen before triggering the full-house bonus; and it reads the closing countdown to plan the end of the round so no received guest is left unserved.

## Useful debug settings (`laotao_config.json`)

| Key | Meaning |
|---|---|
| `business_mode` | `试营业` (trial) / `正式经营` (regular) |
| `debug_files` | When `true`, saves screenshots to `test_channel/` when something goes wrong |
| `trace` | When `true`, saves screenshots at key points to `test_channel/trace/` |
| `save_places` | When `true`, saves frames at the drink station and tables to collect positioning data |
| `avoid_cpus` | Keeps the game and this program off specific CPU cores, e.g. `[10, 11]`; default `[]` means no restriction |
| `dish_profile` | Main-dish setup: `蛋糕` (cheesecake, V2.2 default) / `肉卷` (meat roll, V2.1); the 「主菜」 switch in the window changes this |
| `skip_laotao` | Gourmet guests (by number) who order two dishes our dish can't satisfy are held back (set by the main-dish setup: cheesecake `[1, 2, 4]`, meat roll `[1, 3, 4]`) |

Running `python laotao_bot.py` directly opens the developer UI, where you can move manually, test individual actions and tweak parameters.

## Notes

- MaaEnd support is recommended (see "Recommended: use MaaEnd to get back to the counter" above). MaaEnd (AGPL-3.0) is **not included** in this repository; users install it themselves and point the program at its folder. The MaaFramework Python binding `maafw` it needs is an optional entry in requirements.txt.
- Game screenshots and icons used for recognition are copyrighted by the game's developer and are used only for recognition.
- For learning and personal use only. Use at your own risk.
