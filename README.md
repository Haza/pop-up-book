# Pop-up Book

An [Obsidian](https://obsidian.md) theme made of cut paper. Your note is a sheet in the middle of a pop-up landscape, and the scenery follows your reading: as you scroll, the sun goes down, the moon rises, a balloon takes off and the hills stand up.

No plugin is needed. With [Style Settings](https://community.obsidian.md/plugins/obsidian-style-settings), you can choose between five scenes and adjust the rest.

| Top of the note | Halfway | End of the note |
| --- | --- | --- |
| ![Day, at the top of a note](images/seaside-day.jpg) | ![Sunset, halfway through](images/seaside-sunset.jpg) | ![Night, at the end](images/seaside-night.jpg) |

## What moves

- **Folders** are paper tabs that lean back. They straighten up when you point at them, and unfold like an accordion when you open them.
- **Shadows** in the file explorer and under the sheet turn with the sun.
- **Level 2 and 3 headings** carry little buildings and trees that stand up as they come into view. In reading view, the title ribbons and callouts unfold too.
- **Menus and the command palette** open like a card.

Everything stops when your system asks for reduced motion.

## Five scenes

| | While reading | End of the note |
| --- | --- | --- |
| **Seaside village** (default) | ![Seaside village](images/seaside-sunset.jpg) | ![Seaside village at night](images/seaside-night.jpg) |
| **Autumn** | ![Autumn](images/autumn.jpg) | ![Autumn at night](images/autumn-night.jpg) |
| **Winter** | ![Winter](images/winter.jpg) | ![Winter at night](images/winter-night.jpg) |
| **Desert** | ![Desert](images/desert.jpg) | ![Desert at night](images/desert-night.jpg) |
| **City** | ![City](images/city.jpg) | ![City at night](images/city-night.jpg) |

Each scene brings its own landscape, sky, folder colors and title ribbon. All of them work in dark mode.

| Dark, seaside | Dark, winter |
| --- | --- |
| ![Dark mode with the seaside scene](images/dark.jpg) | ![Dark mode with the winter scene](images/dark-winter.jpg) |

## Settings

Install and enable Style Settings, then open **Settings > Style Settings > Pop-up Book**.

| Setting | Choices |
| --- | --- |
| Scene | Seaside village, Autumn, Winter, Desert, City |
| Time of day | Follows the reading, Always day, Always sunset, Always night |
| Empty sky | Hides the clouds and the balloon |
| Still scenery | Stops the clouds and boats from moving on their own |
| Light paper | White, Cream, Pale blue |
| Plain title ribbons | Removes the buildings and trees on headings |
| No garland | Removes the paper flags at the top of the note |
| Tilt | How far closed folders lean back, from 0 to 40 degrees |
| Colors | From the scene, Pastel, Custom |
| Custom colors | One color for each of the five groups of folders, and one for the title ribbon |

Custom colors are lightened or darkened when needed, so the text on them stays readable.

The first letter of the folder name decides its group:

| Group | First letter or digit |
| --- | --- |
| 1 | A, F, K, P, W, 1, 6 |
| 2 | B, G, M, R, X, 2, 7 |
| 3 | C, H, N, S, Y, 3, 8 |
| 4 | D, I, O, T, Z, 4, 9 |
| 5 | E, J, L, Q, U, V, 0, 5 |

Other names, such as those starting with `_`, are white.

## Installation

1. Download `theme.css` and `manifest.json` from the [latest release](https://github.com/Haza/pop-up-book/releases/latest).
2. Put them in `.obsidian/themes/Pop-up Book/` inside your vault.
3. In Obsidian, open **Settings > Appearance** and select **Pop-up Book**.

## Good to know

- A short note that does not scroll stays in daylight. **Time of day** lets you pick another moment.
- While editing, the title ribbons stay flat so the cursor lands where you click. Only the scenery on them moves.
- Titles use Arial Rounded MT Bold when it is installed, as on macOS, and Trebuchet MS otherwise. Nothing is downloaded.
- Built and tested with Obsidian 1.16.2 on macOS. Windows, Linux and mobile have not been tested.

## Building

`theme.css` is generated. Edit `src/theme.src.css` for the styles or `src/build.py` for the paper scenery, then run:

```bash
python3 src/build.py
```

## License

[MIT](LICENSE)
