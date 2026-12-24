import sys
import cv2
import numpy as np
import pygame


VIDEO = sys.argv[1] if len(sys.argv) > 1 else "eyes.mp4"
SAVE = "save" in sys.argv[2:]   
COLOR = True                    
COLS = 220                     
FONT_SIZE = 9
CHARS = " .':-=+*xoO#%@"        
BG = np.array((5, 4, 12), np.float32)
INTRO = 6.0                     


def main():
    pygame.init()
    font = pygame.font.SysFont("consolas,menlo,couriernew,monospace", FONT_SIZE, bold=True)
    cw, ch = font.size("M")[0], font.get_linesize()

    # har character ki ek chhoti image
    atlas = []
    for c in CHARS:
        s = pygame.Surface((cw, ch))
        s.blit(font.render(c, True, (255, 255, 255)), (0, 0))
        atlas.append(pygame.surfarray.array3d(s)[:, :, 0].T / 255.0)
    atlas = np.array(atlas, np.float32)

    cap = cv2.VideoCapture(VIDEO)
    fps = cap.get(cv2.CAP_PROP_FPS)
    if not 1 <= fps <= 120:
        fps = 30
    small = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        h, w = f.shape[:2]
        rows = max(1, int(COLS * cw * h / w / ch))
        small.append(cv2.resize(f, (COLS, rows), interpolation=cv2.INTER_AREA))
    if not small:
        sys.exit(f"File nahi khuli: {VIDEO}")

    grays = np.array([cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in small], np.float32)
    lo, hi = np.percentile(grays, (2, 98))  # poori video ka ek contrast, taaki flicker na ho
    rows = grays.shape[1]
    size = (COLS * cw // 2 * 2, rows * ch // 2 * 2)
    appear = np.random.random((rows, COLS))

    def draw(i, t):
        g = np.clip((grays[i] - lo) / max(hi - lo, 1), 0, 1) ** 1.3
        idx = (g * (len(CHARS) - 1)).round().astype(int)
        idx[appear > t / INTRO] = 0
        if COLOR:
            col = small[i][:, :, ::-1].astype(np.float32)
            col = np.clip(col * (255 / np.maximum(col.max(axis=2, keepdims=True), 1)) ** 0.6, 0, 255)
        else:
            col = np.full((rows, COLS, 3), 230, np.float32)
        alpha = atlas[idx][..., None]                      # rows, cols, ch, cw, 1
        img = BG + alpha * (col[:, :, None, None, :] - BG)
        img = img.transpose(0, 2, 1, 3, 4).reshape(rows * ch, COLS * cw, 3)
        return img[:size[1], :size[0]].astype(np.uint8)

    if SAVE:
        out = cv2.VideoWriter("ascii_output.mp4", cv2.VideoWriter_fourcc(*"mp4v"), fps, size)
        for i in range(len(small)):
            out.write(draw(i, i / fps)[:, :, ::-1])
        out.release()
        print("Ban gayi: ascii_output.mp4")
        return

    screen = pygame.display.set_mode(size)
    pygame.display.set_caption("ASCII Eyes")
    clock = pygame.time.Clock()
    start = pygame.time.get_ticks()
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT or (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE):
                pygame.quit()
                return
        t = (pygame.time.get_ticks() - start) / 1000
        img = draw(int(t * fps) % len(small), t)
        pygame.surfarray.blit_array(screen, img.swapaxes(0, 1))
        pygame.display.flip()
        clock.tick(fps)


if __name__ == "__main__":
    main()