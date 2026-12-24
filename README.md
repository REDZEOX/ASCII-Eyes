<div align="center">

# ✦ REDZEOX — EYES ✦

### `A little motion. A little magic. A world made of characters.`

<img src="https://img.shields.io/badge/PROJECT-ASCII%20EYES-111827?style=for-the-badge&labelColor=7c3aed" alt="Project badge">
<img src="https://img.shields.io/badge/HOSTING-GITHUB%20PAGES-111827?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Pages badge">
<img src="https://img.shields.io/badge/MADE%20BY-REDZEOX-111827?style=for-the-badge" alt="Made by REDZEOX">

<br>

**An experimental browser-based ASCII video experience, with a soundtrack.**

[Explore the project](https://redzeox.github.io/ASCII-Eyes/)

</div>

---

## ◈ About

**REDZEOX — Eyes** turns video frames into a field of text characters, creating an animated ASCII-art effect right in your browser.

The project includes:

- Animated ASCII-style visuals.
- The included source video: `eyes.mp4`.
- Background music from `assets/REDZEOX.mp3`.
- Playback and volume controls (where provided by the page).
- A responsive layout for desktop and mobile browsers.

> This is a browser version of the experience. The original Python script is kept as source/reference code; GitHub Pages does not run Python scripts.

## ◈ Project files

```text
Eyes/
├── index.html          # Website entry point
├── eyes.mp4            # Video used by the visual
├── assets/
│   └── REDZEOX.mp3     # Background soundtrack
└── README.md           # Project information & deployment guide
```

**Keep these names and folder paths unchanged** unless you also update the matching paths inside `index.html`.

---

## ◈ How to deploy on GitHub Pages

<details>
<summary><strong>▸ Open deployment guide</strong></summary>

<br>

### 1. Open your repository

Go to **REDZEOX / Eyes** on GitHub:

https://github.com/REDZEOX/Eyes

### 2. Upload the website files

1. Extract the project ZIP on your device.
2. Open the extracted project folder.
3. Upload `index.html`, `eyes.mp4`, and the `assets` folder to the **root** of the repository.
4. Upload this `README.md` too, if you want the guide displayed on GitHub.
5. If GitHub asks, choose **Commit changes**.

Your repository should look like this:

```text
Eyes/
├── index.html
├── eyes.mp4
├── assets/
│   └── REDZEOX.mp3
└── README.md
```

### 3. Enable GitHub Pages

1. In the repository, open **Settings**.
2. Select **Pages** from the sidebar.
3. Under **Build and deployment**, choose **Deploy from a branch**.
4. Select branch **main** and folder **/(root)**.
5. Press **Save**.

Leave **Custom domain** empty. It is not required for the standard GitHub Pages address.

### 4. Wait for deployment

Open the **Actions** tab and check the latest Pages deployment. When it finishes successfully, visit:

**https://redzeox.github.io/Eyes/**

The first deployment or a new update can take a few minutes to appear.

### 5. If the page does not load

- Confirm `index.html` is in the repository root (not inside another folder).
- Confirm the video is named exactly `eyes.mp4`.
- Confirm the music file is at `assets/REDZEOX.mp3`.
- Check **Settings → Pages** and make sure `main` and `/(root)` are selected.
- Check **Actions** for a failed deployment.
- If you see an old version, refresh the page or try a private/incognito tab.

</details>

---

## ◈ Notes

- Background audio may require a tap on the page or its Play button. This is a browser autoplay restriction, especially on phones.
- Keep the video and audio files in the locations shown above so the page can find them.
- Only use audio and video files you have permission to publish.

---

<div align="center">

### `REDZEOX`

**Built with curiosity. Shared with character.**

<sub>✦ Thanks for visiting. Keep creating. ✦</sub>

</div>
